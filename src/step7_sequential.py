"""Step 7: sequential Bayesian model comparison (M3 vs M4) with CALIBRATED priors.
Usage: python step7_sequential.py COHORT F NOBS K SEED   (appends to results_step7.json)
Each observer: calibration estimate z_hat = z_true + N(0,F) (SD units); M3 prior z~N(z_hat,F); M4 adds 4th cone
(shift~U(2,14) nm, g4~logU(.05,1)).  Decision when |log10 BF|>=2; max 400 trials.  Designs: fixed vs adaptive (info gain)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
import numpy as np, sys, json, time, os
from step6_multimodulation import *
cohort, F, nobs, K, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
sd = np.array([SD["lens"]/100, SD["mac"]/100, SD["odL"]/100, SD["odM"]/100, SD["odS"]/100, SD["shL"], SD["shM"], SD["shS"]])
def obs_from(z):
    return dict(k_lens=max(.1,1+z[0]*sd[0]), k_mac=max(0,1+z[1]*sd[1]), odL=max(.2,1+z[2]*sd[2]), odM=max(.2,1+z[3]*sd[3]),
                odS=max(.2,1+z[4]*sd[4]), shL=z[5]*sd[5], shM=z[6]*sd[6], shS=z[7]*sd[7])
def z_of(o): return np.array([(o["k_lens"]-1)/sd[0], (o["k_mac"]-1)/sd[1], (o["odL"]-1)/sd[2], (o["odM"]-1)/sd[3], (o["odS"]-1)/sd[4], o["shL"]/sd[5], o["shM"]/sd[6], o["shS"]/sd[7]])
rng = np.random.default_rng(seed); t0 = time.time(); rows = []
for i in range(nobs):
    o = sample_observers(1, rng)[0]
    if cohort == "variable": L, f = contrasts(o); pt = p_table(L, f, 0.0, 1.0)
    elif cohort == "pooled": L, f = contrasts(o, 6.0, pooled=True); pt = p_table(L, f, 0.0, 1.0)
    elif cohort == "lowgain": L, f = contrasts(o, 3.0); pt = p_table(L, f, 0.2, 1.0)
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
        dec, n, lbf = run_observer(pt, T3, T4, design, rng, nmax=400)
        r[design] = [dec, n, float(lbf)]
    rows.append(r)
    if i == 0: print(f"first observer took {time.time()-t0:.1f}s", flush=True)
fn = str(ROOT / "data" / "results_step7.json"); old = json.load(open(fn)) if os.path.exists(fn) else []
json.dump(old + rows, open(fn, "w"))
for d in ["fixed", "adaptive"]:
    c = {k: sum(r[d][0] == k for r in rows) for k in ["tetra", "tri", "undecided"]}
    nn = [r[d][1] for r in rows if r[d][0] != "undecided"]
    print(f"{cohort:10s} F={F} {d:8s} tetra {c['tetra']:3d} tri {c['tri']:3d} undecided {c['undecided']:3d} | median trials (decided) {np.median(nn) if nn else float('nan'):.0f}")
print(f"({time.time()-t0:.0f}s)")
