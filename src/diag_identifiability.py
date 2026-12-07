"""Identifiability: how well can the best-fitting physiological TRICHROMAT (M3, within +-3 SD of Asano prior)
mimic each observer's response pattern across the stimulus set?  Reports min mean Bernoulli-KL per trial (nats)
and implied trials to reach BF=100 (ln100/KL).  Large KL => separable; tiny KL => non-identifiable."""
import numpy as np, sys
from scipy.optimize import minimize
from step6_multimodulation import *

def kl(p, q): return p*np.log(p/q) + (1-p)*np.log((1-p)/(1-q))
sscale = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
sd = np.array([SD["lens"]/100, SD["mac"]/100, SD["odL"]/100, SD["odM"]/100, SD["odS"]/100, SD["shL"], SD["shM"], SD["shS"]])
def obs_from(z):   # z in SD units
    return dict(k_lens=max(.1,1+z[0]*sd[0]), k_mac=max(0,1+z[1]*sd[1]), odL=max(.2,1+z[2]*sd[2]), odM=max(.2,1+z[3]*sd[3]),
                odS=max(.2,1+z[4]*sd[4]), shL=z[5]*sd[5], shM=z[6]*sd[6], shS=z[7]*sd[7])
def best_trichromat(ptrue, rng, restarts=2):
    def obj(z):
        q = p_table(*contrasts(obs_from(z)), 0.0, sscale)
        return kl(ptrue, q).mean() + 0.5*1e-4*np.sum(np.square(z))   # tiny prior pull
    best = np.inf; qbest = None
    for r in range(restarts):
        z0 = rng.normal(0, 1, 8) if r else np.zeros(8)
        res = minimize(obj, z0, method="Powell", bounds=[(-3,3)]*8, options=dict(maxiter=300, xtol=1e-2, ftol=1e-6))
        if res.fun < best: best = res.fun; qbest = p_table(*contrasts(obs_from(res.x)), 0.0, sscale)
    return best, qbest
rng = np.random.default_rng(5)
print(f"primaries n={NP} (null-space dim {ND}); sigma scale {sscale}; stimulus set: {J}.  min mean KL/trial (nats) of best trichromat vs truth")
for c in os.environ.get("COHORTS","variable,strong").split(","):
    ks = []; mx = []
    for _ in range(3):
        pt = truth_table(c, rng, sscale); kb, qb = best_trichromat(pt, rng); ks.append(kb); mx.append(kl(pt, qb).max())
    ks = np.array(ks)
    print(f"  {c:9s} median KL {np.median(ks):.4f}   10-90%: {np.percentile(ks,10):.4f}-{np.percentile(ks,90):.4f}   -> trials to BF100 ~ {np.log(100)/max(np.median(ks),1e-9):.0f}  | best single stimulus KL {np.median(mx):.4f}", flush=True)
