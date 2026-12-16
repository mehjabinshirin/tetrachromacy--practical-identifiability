"""Figure 8: ROC curves for the sequential Bayesian test (from data/results_step9_roc.json).  Figure 9: original schematic of cone mosaics."""
import json, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from collections import defaultdict
ROOT = Path(__file__).resolve().parent.parent
plt.rcParams.update({"font.size": 18, "axes.labelsize": 20, "axes.titlesize": 20, "legend.fontsize": 15, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.linewidth": 1.6, "savefig.dpi": 300, "savefig.bbox": "tight"})
C4, GR, DK, LT = "#e08a00", "#666666", "#a05a00", "#c9a063"
CS, CM, CL = "#3b6fb6", "#2e9e5b", "#d1495b"

R = json.load(open(ROOT / "data" / "results_step9_roc.json")); S = defaultdict(lambda: defaultdict(list))
for r in R:
    for d in ("adaptive", "fixed"): S[(r["cohort"], r["F"])][d].append(r[d][0])
def roc(pos, neg):
    pos, neg = np.array(pos), np.array(neg); th = np.unique(np.concatenate([pos, neg, [0, 4.5]]))[::-1]
    return np.array([np.mean(neg >= t) for t in th]), np.array([np.mean(pos >= t) for t in th])
def auc(pos, neg):
    pos, neg = np.array(pos), np.array(neg); return np.mean(pos[:, None] > neg[None, :]) + 0.5*np.mean(pos[:, None] == neg[None, :])
curves = [("12 nm carrier, adaptive (M peak ±0.3 nm)", "carrier12", 0.2, "adaptive", 0.2, C4, "-", 3.8),
          ("6 nm carrier, adaptive (±0.3 nm)", "carrier6", 0.2, "adaptive", 0.2, DK, "-", 3.8),
          ("6 nm carrier, adaptive (±0.75 nm)", "carrier6", 0.5, "adaptive", 0.5, LT, "--", 3.2),
          ("6 nm carrier, random schedule (±0.3 nm)", "carrier6", 0.2, "fixed", 0.2, GR, ":", 3.8)]
fig, ax = plt.subplots(figsize=(9, 6))
for lab, car, F, d, cF, col, ls, lw in curves:
    pos, neg = S[(car, F)][d], S[("variable", cF)][d]; x, y = roc(pos, neg)
    ax.step(x, y, where="post", color=col, ls=ls, lw=lw, label=f"{lab}: AUC {auc(pos, neg):.3f}")
    if d == "adaptive" and F == 0.2 or d == "fixed":
        ax.plot(np.mean(np.array(neg) >= 2), np.mean(np.array(pos) >= 2), "*", color=col, ms=19, mec="k", mew=1.0, zorder=5)
ax.set_xlim(-0.003, 0.10); ax.set_ylim(0, 1.03); ax.set_xlabel("False-call rate in simulated trichromats"); ax.set_ylabel("Detection rate of carriers")
ax.set_xticks([0, 0.02, 0.04, 0.06, 0.08, 0.10]); ax.set_xticklabels(["0", "2%", "4%", "6%", "8%", "10%"]); ax.set_yticks([0, .2, .4, .6, .8, 1.0]); ax.set_yticklabels(["0", "20%", "40%", "60%", "80%", "100%"])
ax.legend(frameon=False, loc="lower right", bbox_to_anchor=(1.02, 0.02)); ax.set_title("ROC of the sequential Bayesian test (stars: Bayes factor 100)", loc="left", fontsize=19)
fig.savefig(ROOT / "figures" / "fig8_roc.png"); plt.close(fig)
for lab, car, F, d, cF, *_ in curves:
    pos, neg = S[(car, F)][d], S[("variable", cF)][d]; print(f"{lab}: AUC {auc(pos, neg):.3f}; at BF 100: detection {np.mean(np.array(pos)>=2):.2f}, false calls {np.mean(np.array(neg)>=2):.3f} (n={len(pos)} carriers, {len(neg)} controls)")

# ---- Figure 9: original schematic of retinal cone mosaics (illustrative only; proportions and positions are not data) ----
rng = np.random.default_rng(3)
def mosaic(ax, four):
    ax.set_aspect("equal"); ax.axis("off"); pts = []
    for row in range(9):
        for col in range(11):
            pts.append((col + 0.5*(row % 2), row*0.866))
    for (x, y) in pts:
        u = rng.random()
        if four: c = CS if u < 0.08 else (C4 if u < 0.38 else (CM if u < 0.62 else CL))
        else:    c = CS if u < 0.08 else (CM if u < 0.42 else CL)
        ax.add_patch(plt.Circle((x, y), 0.40, fc=c, ec="white", lw=1.5))
    ax.set_xlim(-0.6, 11.1); ax.set_ylim(-0.6, 8.3)
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6)); fig.subplots_adjust(bottom=0.16)
mosaic(axs[0], False); axs[0].set_title("Trichromat: S, M, L cones", fontsize=19)
mosaic(axs[1], True); axs[1].set_title("Carrier: S, M, fourth, L cones", fontsize=19)
for c, lab, x in [(CS, "S", 0.15), (CM, "M", 0.30), (C4, "fourth", 0.45), (CL, "L", 0.62)]:
    fig.text(x, 0.115, "\u25cf", color=c, fontsize=30, va="center", ha="center"); fig.text(x+0.025, 0.115, lab, fontsize=17, va="center")
fig.text(0.74, 0.115, "schematic, not to scale", fontsize=14, color=GR, va="center", style="italic")
fig.savefig(ROOT / "figures" / "fig9_cone_mosaic_schematic.png"); plt.close(fig)
