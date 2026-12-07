"""Observer-specific calibration test.  The trichromat mimic may deviate from the observer's TRUE trichromatic parameters
by at most +-f prior SDs (Asano) on each of 8 parameters.  f=3 ~ uncalibrated; f small = well calibrated.
Reports min mean Bernoulli-KL per trial (uniform over stimuli), best-single-stimulus KL, and implied trials to BF 100."""
import numpy as np, sys, time
from scipy.optimize import minimize
from step6_multimodulation import *
delta = float(sys.argv[1]); fs = [float(x) for x in sys.argv[2].split(",")]; nobs = int(sys.argv[3]); sscale = 1.0
sd = np.array([SD["lens"]/100, SD["mac"]/100, SD["odL"]/100, SD["odM"]/100, SD["odS"]/100, SD["shL"], SD["shM"], SD["shS"]])
def obs_from(z):
    return dict(k_lens=max(.1,1+z[0]*sd[0]), k_mac=max(0,1+z[1]*sd[1]), odL=max(.2,1+z[2]*sd[2]), odM=max(.2,1+z[3]*sd[3]),
                odS=max(.2,1+z[4]*sd[4]), shL=z[5]*sd[5], shM=z[6]*sd[6], shS=z[7]*sd[7])
def z_of(o): return np.array([(o["k_lens"]-1)/sd[0], (o["k_mac"]-1)/sd[1], (o["odL"]-1)/sd[2], (o["odM"]-1)/sd[3], (o["odS"]-1)/sd[4], o["shL"]/sd[5], o["shM"]/sd[6], o["shS"]/sd[7]])
def kl(p, q): return p*np.log(p/q) + (1-p)*np.log((1-p)/(1-q))
rng = np.random.default_rng(21); t0 = time.time()
print(f"carrier {delta} nm, g4=1; {J} stimuli; mimic box = true trichromatic parameters +- f SD  (f=1 => M-peak known to +-{SD['shM']:.1f} nm, L +-{SD['shL']:.1f} nm)")
tr = []
for _ in range(nobs):
    o = sample_observers(1, rng)[0]; L, f = contrasts(o, delta); tr.append((o, p_table(L, f, 1.0, sscale)))
for fv in fs:
    ks, mx = [], []
    for o, pt in tr:
        zt = z_of(o); bnds = [(z-fv, z+fv) for z in zt]
        obj = lambda z: kl(pt, p_table(*contrasts(obs_from(z)), 0.0, sscale)).mean()
        res = minimize(obj, zt, method="Powell", bounds=bnds, options=dict(maxiter=300, xtol=1e-2, ftol=1e-7))
        ks.append(res.fun); mx.append(kl(pt, p_table(*contrasts(obs_from(res.x)), 0.0, sscale)).max())
    k, m = np.median(ks), np.median(mx)
    print(f"  f={fv:4.2f}  mean KL {k:.4f} (trials to BF100 ~{np.log(100)/k:6.0f})   best-stimulus KL {m:.4f} (~{np.log(100)/m:5.0f})", flush=True)
print(f"({time.time()-t0:.0f}s)")
