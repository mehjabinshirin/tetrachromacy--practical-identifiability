"""Phase 1 Step 6: multi-modulation protocol + Bayesian model comparison.
M3: trichromat with unknown physiological leak (Asano prior).  M4: same + a 4th cone (shift ~U(2,14) nm, gain g4 ~ logU(.05,1)).
Stimuli: 2-D plane of modulations that are LMS-silent for the NOMINAL observer (5 Set-C primaries); 8 directions x 4 amplitudes (0.04-0.32 of gamut max).
Observer: ideal 3AFC with independent Gaussian noise per channel (cone-contrast units); Bernoulli outcomes.
ASSUMED noise (percent cone contrast, per channel): L,M 0.5, S 1.5, 4th 0.5 (x sigma_scale)."""
import numpy as np, sys, time
from scipy.special import logsumexp
from scipy.stats import norm
from ssmodel import *

import os
BG = 0.5; PEAKS = [float(x) for x in os.environ.get('PEAKS','430,505,545,580,620').split(',')]; FWHM = 25.0
SIG = np.array([0.5, 0.5, 1.5]) / 100       # order: S? -> we use (S,M,L) below
SIG_SML = np.array([1.5, 0.5, 0.5]) / 100; SIG4 = 0.5/100

def gauss(p):
    g = np.exp(-0.5*((wl-p)/(FWHM/2.355))**2); return g/g.sum()
P = np.stack([gauss(p) for p in PEAKS], axis=1); NP = P.shape[1]; b = np.full(NP, BG)

# stimulus set -------------------------------------------------------------
# PLANES = assumed anomalous-M shifts (nm); each plane is silent for the triple (S, M shifted by that amount, L) with nominal filtering.
PLANES = [float(x) for x in os.environ.get('PLANES', '0').split(',')]
def _null(delta_a):
    C = cones_for().copy(); C[1] = cone_energy("M", wl, delta_a)
    _, _, Vt = np.linalg.svd(C @ P); return Vt[3:].T
dirs = []; _r = np.random.default_rng(99)
for da in PLANES:
    U = _null(da); ND = U.shape[1]
    nd = (8 if len(PLANES) == 1 else 4) if ND == 2 else 16
    for i in range(nd):
        if ND == 2: ph = np.pi*i/nd; c = np.array([np.cos(ph), np.sin(ph)])
        else: c = _r.normal(size=ND); c /= np.linalg.norm(c)
        w = U @ c; dirs.append(w*(BG/np.max(np.abs(w))))
AMPS = [0.04, 0.08, 0.16, 0.32] if len(PLANES) == 1 else [0.05, 0.12, 0.3]
STIM = [(w, a) for w in dirs for a in AMPS]; J = len(STIM)
WM = np.stack([w*a for w, a in STIM], axis=1)   # NP x J

# psychometric: 3AFC (known signal direction) P(correct | d')
_x = np.linspace(-10, 45, 6001); _d = np.linspace(0, 40, 2001)
PC = np.array([np.trapezoid(norm.pdf(_x-d)*norm.cdf(_x)**2, _x) for d in _d])
def pcorr(d): return np.interp(d, _d, PC)

def contrasts(obs, delta=None, pooled=False):
    """Per-stimulus cone-contrast vectors (J x 3 [S,M,L]) and 4th-cone contrast (J,) for one observer dict."""
    C = cones_for(obs)
    CP = C @ P
    L = (CP @ WM).T / (CP @ b)[None, :]                        # J x 3
    f = np.zeros(J)
    if delta is not None:
        c4 = cone_energy("M", wl, obs["shM"]+delta, obs["k_lens"], obs["k_mac"], obs["odM"])
        cp4 = c4 @ P
        f = (cp4 @ WM) / (cp4 @ b)
    if pooled:
        L = L.copy(); L[:,1] = 0.5*(L[:,1] + f); f = np.zeros(J)
    return L, f

def p_table(L, f, g4, sscale):
    d2 = ((L/(SIG_SML*sscale))**2).sum(1) + (g4*f/(SIG4*sscale))**2
    return np.clip(pcorr(np.sqrt(d2)), 1e-6, 1-1e-6)

def build_prior(K, sscale, rng):
    obs3 = sample_observers(K, rng); obs4 = sample_observers(K, rng)
    T3 = np.array([p_table(*contrasts(o), 0.0, sscale) for o in obs3])
    T4 = []
    for o in obs4:
        dl = rng.uniform(2, 14); g = np.exp(rng.uniform(np.log(.05), 0))
        L, f = contrasts(o, dl); T4.append(p_table(L, f, g, sscale))
    return T3, np.array(T4)

def truth_table(cohort, rng, sscale):
    if cohort == "standard":  o = None;  L, f = contrasts(dict(k_lens=1,k_mac=1,odL=1,odM=1,odS=1,shL=0,shM=0,shS=0)); return p_table(L, f, 0, sscale)
    o = sample_observers(1, rng)[0]
    if cohort == "variable": L, f = contrasts(o); return p_table(L, f, 0, sscale)
    if cohort == "pooled":   L, f = contrasts(o, 6.0, pooled=True); return p_table(L, f, 0, sscale)
    if cohort == "low-gain": L, f = contrasts(o, 3.0); return p_table(L, f, 0.2, sscale)
    if cohort.startswith("carrier"): L, f = contrasts(o, float(cohort[7:])); return p_table(L, f, 1.0, sscale)
    if cohort == "strong":   L, f = contrasts(o, 6.0); return p_table(L, f, 1.0, sscale)

def H(p): p = np.clip(p, 1e-9, 1-1e-9); return -(p*np.log(p) + (1-p)*np.log(1-p))

def run_observer(ptrue, T3, T4, design, rng, nmax=100, thr=2.0):
    lp3, lq3, lp4, lq4 = np.log(T3), np.log(1-T3), np.log(T4), np.log(1-T4)
    ll3 = np.zeros(len(T3)); ll4 = np.zeros(len(T4)); K3, K4 = len(T3), len(T4)
    order = rng.permutation(J); lbf = 0.0
    for t in range(nmax):
        if design == "fixed": j = order[t % J]
        else:
            m3, m4 = logsumexp(ll3)-np.log(K3), logsumexp(ll4)-np.log(K4)
            pi4 = 1/(1+np.exp(m3-m4)); pi3 = 1-pi4
            p3 = np.exp(ll3-logsumexp(ll3)) @ T3; p4 = np.exp(ll4-logsumexp(ll4)) @ T4
            j = int(np.argmax(H(pi3*p3+pi4*p4) - pi3*H(p3) - pi4*H(p4)))
        ok = rng.random() < ptrue[j]
        ll3 += lp3[:,j] if ok else lq3[:,j]; ll4 += lp4[:,j] if ok else lq4[:,j]
        lbf = (logsumexp(ll4)-np.log(K4) - (logsumexp(ll3)-np.log(K3)))/np.log(10)
        if abs(lbf) >= thr: return ("tetra" if lbf > 0 else "tri"), t+1, lbf
    return "undecided", nmax, lbf

if __name__ == "__main__":
    sscale = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    nobs = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    K = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
    rng = np.random.default_rng(11); t0 = time.time()
    T3, T4 = build_prior(K, sscale, rng)
    print(f"sigma scale {sscale}, {nobs} observers/cohort, K={K} prior samples/model (prior built in {time.time()-t0:.0f}s)")
    print("stimuli: 8 null-plane directions x 2 amplitudes; decision at |log10 BF| >= 2 (BF 100); max 100 trials\n")
    res = {}
    for design in ["fixed", "adaptive"]:
        print(f"== {design} stimulus selection ==")
        print("cohort      | called tetra | called tri | undecided | median trials to decision")
        for c in ["standard", "variable", "pooled", "low-gain", "strong"]:
            out = [run_observer(truth_table(c, rng, sscale), T3, T4, design, rng) for _ in range(nobs)]
            n = len(out); cnt = {k: sum(o[0]==k for o in out)/n for k in ["tetra","tri","undecided"]}
            dec = [o[1] for o in out if o[0] != "undecided"]
            res[(design, c)] = cnt
            print(f"{c:11s} |    {cnt['tetra']:5.2f}     |   {cnt['tri']:5.2f}    |   {cnt['undecided']:5.2f}   | {np.median(dec) if dec else float('nan'):5.0f}")
        sens = res[(design,'strong')]['tetra']; spec = 1-res[(design,'variable')]['tetra']; spec_p = 1-res[(design,'pooled')]['tetra']
        print(f"  sens(strong)={sens:.2f}  spec(variable)={spec:.3f}  spec(pooled)={spec_p:.3f}")
        for p in (1e-1, 1e-2, 1e-3):
            fpr = 1-spec; ppv = sens*p/(sens*p + fpr*(1-p)) if (sens*p+fpr*(1-p))>0 else float('nan')
            print(f"  PPV at base rate {p:g}: {ppv:.3f}", "(FPR=0 in this sample: PPV not estimable, bound only)" if fpr==0 else "")
        print()
    print(f"total {time.time()-t0:.0f}s")
