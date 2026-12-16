"""Step 9: ROC data. Same observers/models as step7 (calibrated priors) but the sequential test is NOT stopped at BF 100:
the decision statistic is the maximum log10 Bayes factor reached within 400 trials (stop early only if it exceeds 4).
Sweeping a threshold t on this statistic gives (false-call rate, detection rate) pairs for the sequential test.
Usage: python src/step9_roc.py COHORT F NOBS K SEED   (appends to data/results_step9_roc.json)
Both designs (random fixed schedule and adaptive) are run on the same observer."""
import numpy as np, sys, json, time, os
from pathlib import Path
from scipy.special import logsumexp
from step6_multimodulation import *
ROOT = Path(__file__).resolve().parent.parent
cohort, F, nobs, K, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
sd = np.array([SD["lens"]/100, SD["mac"]/100, SD["odL"]/100, SD["odM"]/100, SD["odS"]/100, SD["shL"], SD["shM"], SD["shS"]])
def obs_from(z):
    return dict(k_lens=max(.1,1+z[0]*sd[0]), k_mac=max(0,1+z[1]*sd[1]), odL=max(.2,1+z[2]*sd[2]), odM=max(.2,1+z[3]*sd[3]),
                odS=max(.2,1+z[4]*sd[4]), shL=z[5]*sd[5], shM=z[6]*sd[6], shS=z[7]*sd[7])
def z_of(o): return np.array([(o["k_lens"]-1)/sd[0], (o["k_mac"]-1)/sd[1], (o["odL"]-1)/sd[2], (o["odM"]-1)/sd[3], (o["odS"]-1)/sd[4], o["shL"]/sd[5], o["shM"]/sd[6], o["shS"]/sd[7]])

def run_track(ptrue, T3, T4, design, rng, nmax=400, stop=4.0):
    lp3, lq3, lp4, lq4 = np.log(T3), np.log(1-T3), np.log(T4), np.log(1-T4)
    ll3 = np.zeros(len(T3)); ll4 = np.zeros(len(T4)); K3, K4 = len(T3), len(T4)
    order = rng.permutation(J); mx = 0.0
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
        mx = max(mx, lbf)
        if mx >= stop: break
    return float(mx), t+1

rng = np.random.default_rng(seed); t0 = time.time(); rows = []
for i in range(nobs):
    o = sample_observers(1, rng)[0]
    if cohort == "variable": L, f = contrasts(o); pt = p_table(L, f, 0.0, 1.0)
    elif cohort.startswith("carrier"): L, f = contrasts(o, float(cohort[7:])); pt = p_table(L, f, 1.0, 1.0)
    zhat = z_of(o) + rng.normal(0, F, 8)
    T3 = np.array([p_table(*contrasts(obs_from(zhat + rng.normal(0, F, 8))), 0.0, 1.0) for _ in range(K)])
    T4 = []
    for _ in range(K):
        oo = obs_from(zhat + rng.normal(0, F, 8)); dl = rng.uniform(2, 14); g = np.exp(rng.uniform(np.log(.05), 0))
        L2, f2 = contrasts(oo, dl); T4.append(p_table(L2, f2, g, 1.0))
    T4 = np.array(T4)
    r = {"cohort": cohort, "F": F}
    for design in ["fixed", "adaptive"]:
        mx, n = run_track(pt, T3, T4, design, rng); r[design] = [mx, n]
    rows.append(r)
fn = ROOT / "data" / "results_step9_roc.json"; old = json.load(open(fn)) if fn.exists() else []
json.dump(old + rows, open(fn, "w"))
a = np.array([r["adaptive"][0] for r in rows]); b = np.array([r["fixed"][0] for r in rows])
print(f"{cohort} F={F} n={nobs}: share with max log10BF >= 2: adaptive {np.mean(a>=2):.2f}, fixed {np.mean(b>=2):.2f}  ({time.time()-t0:.0f}s)")
