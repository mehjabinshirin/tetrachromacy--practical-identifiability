"""Phase 1, Step 3: virtual trichromat ensemble + residual L/M/S contrast of a
silent-substitution stimulus designed for the NOMINAL observer.
PLACEHOLDER pre-receptoral templates (analytic approximations, NOT CIE 2006 tables):
  lens OD(l)  = 1.76*exp(-(l-400)/45)      macular OD(l) = 0.35*exp(-0.5((l-460)/30)^2)
Replace with Stockman-Sharpe/Asano tables before drawing real conclusions."""
import numpy as np
from scipy.optimize import linprog
from step1_rho import govardovskii_a1, wl, S_PEAK, M_PEAK, L_PEAK
from step2_nullspace_contrast import primary

D_LENS = 1.76*np.exp(-(wl-400)/45.0)
D_MAC  = 0.35*np.exp(-0.5*((wl-460)/30.0)**2)
BG = 0.5
rng = np.random.default_rng(0)

def filt(ls=1.0, ms=1.0): return 10**-(ls*D_LENS + ms*D_MAC)

def cones3(dS=0., dM=0., dL=0., ls=1., ms=1.):
    f = filt(ls, ms)
    return np.stack([govardovskii_a1(S_PEAK+dS)*f, govardovskii_a1(M_PEAK+dM)*f, govardovskii_a1(L_PEAK+dL)*f])

def sample(n, sd_lens, sd_mac, sd_lmax):
    ls = np.clip(rng.normal(1, sd_lens, n), 0.2, None); ms = np.clip(rng.normal(1, sd_mac, n), 0, None)
    d = rng.normal(0, sd_lmax, (n, 3))
    return [(d[i,0]*0.65, d[i,1], d[i,2], ls[i], ms[i]) for i in range(n)]  # S jitter ~0.65x

def design(peaks, fwhm, shift, obs=None, eps=None):
    P = np.stack([primary(p, fwhm) for p in peaks], axis=1)
    f0 = filt(); c4 = govardovskii_a1(M_PEAK+shift)*f0
    a4 = c4 @ P; bg4 = a4.sum()*BG
    A3n = cones3() @ P
    if eps is None:   # nominal-observer-only design
        r = linprog(-a4, A_eq=A3n, b_eq=np.zeros(3), bounds=[(-BG,1-BG)]*5)
    else:             # ensemble-robust: |residual contrast| <= eps for all observers
        Aub, bub = [], []
        for o in obs:
            A3 = cones3(*o) @ P; bg = A3.sum(1)*BG
            for k in range(3):
                Aub += [A3[k]/bg[k], -A3[k]/bg[k]]; bub += [eps, eps]
        r = linprog(-a4, A_ub=np.array(Aub), b_ub=np.array(bub), bounds=[(-BG,1-BG)]*5)
    return P, r.x, (a4 @ r.x)/bg4

def residuals(P, w, obs):
    out = []
    for o in obs:
        A3 = cones3(*o) @ P
        out.append(np.abs(A3 @ w)/(A3.sum(1)*BG))
    return 100*np.array(out)   # % cone contrast, columns S,M,L

if __name__ == "__main__":
    peaks, fwhm, shift = [430,490,540,590,640], 25, 6
    for tag, sds in [("paper SDs (15%,20%,2nm)", (.15,.20,2.0)), ("Asano-like SDs (19%,37%,2nm)", (.187,.365,2.0))]:
        obs = sample(500, *sds)
        P, w, c4c = design(peaks, fwhm, shift)
        R = residuals(P, w, obs)
        print(f"\n=== {tag} | nominal-observer design, 4th-cone signal = {100*c4c:.2f}% ===")
        print("Residual cone contrast in trichromats (%), median / 95th pct:")
        for k, n in enumerate("SML"): print(f"  {n}: {np.median(R[:,k]):.2f} / {np.percentile(R[:,k],95):.2f}")
        print(f"  fraction of observers with any residual > 4th-cone signal: {np.mean(R.max(1) > 100*c4c):.2f}")
        print("Ensemble-robust design (eps = max allowed residual contrast):")
        for eps in [0.005, 0.01, 0.02, 0.05]:
            _, wr, cr = design(peaks, fwhm, shift, obs[:200], eps)
            print(f"  eps={100*eps:4.1f}%  -> 4th-cone contrast {100*cr:.2f}%")
