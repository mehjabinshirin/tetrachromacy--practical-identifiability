"""Step 8: calibration-bias sensitivity.  Usage: python step8_bias.py COHORT BIAS_NM FOP FPRE NOBS K SEED
Calibration estimate z_hat = z_true + N(0, F) + bias on the M-cone peak (nm, converted to SD units).
F = FOP (SD units) for the 3 opsin-peak parameters, FPRE for lens/macular/optical densities. Prior = N(z_hat, F) (so bias is unmodelled).
Adaptive design only; decision at |log10 BF|>=2, max 400 trials; results appended to results_step8.json."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
import numpy as np, sys, json, time, os
from step6_multimodulation import *
cohort, bias_nm, FOP, FPRE, nobs, K, seed = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
sd = np.array([SD["lens"]/100, SD["mac"]/100, SD["odL"]/100, SD["odM"]/100, SD["odS"]/100, SD["shL"], SD["shM"], SD["shS"]])
Fv = np.array([FPRE]*5 + [FOP]*3); bias = np.zeros(8); bias[6] = bias_nm/SD["shM"]
def obs_from(z):
    return dict(k_lens=max(.1,1+z[0]*sd[0]), k_mac=max(0,1+z[1]*sd[1]), odL=max(.2,1+z[2]*sd[2]), odM=max(.2,1+z[3]*sd[3]),
                odS=max(.2,1+z[4]*sd[4]), shL=z[5]*sd[5], shM=z[6]*sd[6], shS=z[7]*sd[7])
def z_of(o): return np.array([(o["k_lens"]-1)/sd[0], (o["k_mac"]-1)/sd[1], (o["odL"]-1)/sd[2], (o["odM"]-1)/sd[3], (o["odS"]-1)/sd[4], o["shL"]/sd[5], o["shM"]/sd[6], o["shS"]/sd[7]])
rng = np.random.default_rng(seed); t0 = time.time(); rows = []
for i in range(nobs):
    o = sample_observers(1, rng)[0]
    if cohort == "variable": L, f = contrasts(o); pt = p_table(L, f, 0.0, 1.0)
    elif cohort.startswith("carrier"): L, f = contrasts(o, float(cohort[7:])); pt = p_table(L, f, 1.0, 1.0)
    zhat = z_of(o) + rng.normal(0, 1, 8)*Fv + bias
    T3 = np.array([p_table(*contrasts(obs_from(zhat + rng.normal(0, 1, 8)*Fv)), 0.0, 1.0) for _ in range(K)])
    T4 = []
    for _ in range(K):
        oo = obs_from(zhat + rng.normal(0, 1, 8)*Fv); dl = rng.uniform(2, 14); g = np.exp(rng.uniform(np.log(.05), 0))
        L2, f2 = contrasts(oo, dl); T4.append(p_table(L2, f2, g, 1.0))
    dec, n, lbf = run_observer(pt, T3, np.array(T4), "adaptive", rng, nmax=400)
    rows.append({"cohort": cohort, "bias_nm": bias_nm, "fop": FOP, "fpre": FPRE, "dec": dec, "n": n, "lbf": float(lbf)})
fn = str(ROOT / "data" / "results_step8.json"); old = json.load(open(fn)) if os.path.exists(fn) else []
json.dump(old + rows, open(fn, "w"))
k = sum(r["dec"] == "tetra" for r in rows); nt = [r["n"] for r in rows if r["dec"] == "tetra"]
print(f"{cohort:9s} bias {bias_nm:+.2f} nm  fop {FOP} fpre {FPRE}: called tetra {k}/{nobs} = {100*k/nobs:.0f}%  median trials {np.median(nt) if nt else float('nan'):.0f}  ({time.time()-t0:.0f}s)")
