from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
import os; os.environ["PLANES"] = "0,3,6,9,12"; os.environ["PEAKS"] = "430,505,545,580,620"
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import minimize
from step6_multimodulation import *
plt.rcParams.update({"font.size": 18, "axes.labelsize": 20, "axes.titlesize": 20, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 1.6, "savefig.dpi": 300, "savefig.bbox": "tight"})
C4, GR = "#e08a00", "#666666"
sd = np.array([SD["lens"]/100, SD["mac"]/100, SD["odL"]/100, SD["odM"]/100, SD["odS"]/100, SD["shL"], SD["shM"], SD["shS"]])
def obs_from(z): return dict(k_lens=max(.1,1+z[0]*sd[0]), k_mac=max(0,1+z[1]*sd[1]), odL=max(.2,1+z[2]*sd[2]), odM=max(.2,1+z[3]*sd[3]), odS=max(.2,1+z[4]*sd[4]), shL=z[5]*sd[5], shM=z[6]*sd[6], shS=z[7]*sd[7])
def z_of(o): return np.array([(o["k_lens"]-1)/sd[0], (o["k_mac"]-1)/sd[1], (o["odL"]-1)/sd[2], (o["odM"]-1)/sd[3], (o["odS"]-1)/sd[4], o["shL"]/sd[5], o["shM"]/sd[6], o["shS"]/sd[7]])
def kl(p, q): return p*np.log(p/q) + (1-p)*np.log((1-p)/(1-q))
rng = np.random.default_rng(5); res = []
for i in range(8):
    o = sample_observers(1, rng)[0]; L, f = contrasts(o, 12.0); pt = p_table(L, f, 1.0, 1.0); zt = z_of(o); out = []
    for fv in (3.0, 0.2):
        r = minimize(lambda z: kl(pt, p_table(*contrasts(obs_from(z)), 0.0, 1.0)).mean(), zt, method="Powell", bounds=[(z-fv, z+fv) for z in zt], options=dict(maxiter=400, xtol=1e-2, ftol=1e-7))
        out.append((r.fun, p_table(*contrasts(obs_from(r.x)), 0.0, 1.0)))
    res.append((pt, out)); print(i, f"uncal {out[0][0]:.4f}  cal {out[1][0]:.4f}", flush=True)
k02 = np.array([r[1][1][0] for r in res]); idx = int(np.argsort(k02)[len(k02)//2]); pt, out = res[idx]
print("median-calibrated observer:", idx, f"cal KL {out[1][0]:.4f}; 8-observer median cal KL {np.median(k02):.4f}")
fig, axs = plt.subplots(1, 2, figsize=(12, 5.4), sharey=True)
for ax, (k, q), ttl in [(axs[0], out[0], "Uncalibrated"), (axs[1], out[1], "Calibrated (M peak ±0.3 nm)")]:
    ax.plot([0.3, 1], [0.3, 1], color=GR, lw=1.5, ls="--"); ax.scatter(q, pt, s=90, color=C4, edgecolor="k", lw=0.8, zorder=3)
    ax.set_xlabel("Best-fit trichromat\n(proportion correct)"); ax.set_title(ttl, loc="left"); ax.set_xlim(0.3, 1.02); ax.set_ylim(0.3, 1.02)
    ax.text(0.97, 0.06, f"mean info gap\n{k:.4f} nats/trial", transform=ax.transAxes, ha="right", fontsize=15, color=GR)
axs[0].set_ylabel("12 nm carrier: proportion correct"); fig.suptitle("Can a trichromat mimic a carrier? (typical observer, 1 of 8 sampled)", x=0.02, ha="left", fontsize=19, y=1.02)
fig.savefig(str(ROOT / "figures" / "fig6_mimic.png")); plt.close(fig)
