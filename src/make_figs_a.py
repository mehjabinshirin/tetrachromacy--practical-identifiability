from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import linprog
from ssmodel import *
plt.rcParams.update({"font.size": 18, "axes.labelsize": 20, "axes.titlesize": 21, "legend.fontsize": 16, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.linewidth": 1.6, "figure.dpi": 150, "savefig.dpi": 300, "savefig.bbox": "tight"})
CS, CM, CL, C4, GR = "#3b6fb6", "#2e9e5b", "#d1495b", "#e08a00", "#666666"

# ---- Fig 1: cone sensitivities + fourth cone + orthogonal residual -------------------------------------------------
w = np.arange(400, 701, 1.0)
C3 = cones_for().T
c4 = fourth_cone(6.0)
P3 = C3 @ np.linalg.inv(C3.T @ C3) @ C3.T
res = c4 - P3 @ c4
fig, ax = plt.subplots(figsize=(9, 5.2))
sel = (wl >= 400) & (wl <= 700)
for c, col, lab in [(0, CS, "S"), (1, CM, "M"), (2, CL, "L")]: ax.plot(wl[sel], C3[sel, c], color=col, lw=3, label=f"{lab} cone")
ax.plot(wl[sel], c4[sel], color=C4, lw=3, ls="--", label="Fourth cone (M + 6 nm)")
ax.plot(wl[sel], 10*res[sel] + 0.0, color="k", lw=2, label=r"$(I-P_3)c_4$ (×10)")
ax.fill_between(wl[sel], 0, 10*res[sel], color="k", alpha=0.12)
ax.axhline(0, color=GR, lw=1)
ax.set_xlabel("Wavelength (nm)"); ax.set_ylabel("Relative sensitivity (energy)"); ax.set_xlim(400, 700)
ax.set_ylim(-0.45, 1.6); ax.set_yticks([0, 0.5, 1.0]); ax.legend(frameon=False, loc="upper center", ncol=2, columnspacing=1.2); ax.set_title(f"Fourth cone vs the three standard cones (ρ = {np.linalg.norm(res)/np.linalg.norm(c4):.3f})", loc="left")
fig.savefig(str(ROOT / "figures" / "fig1_cone_curves.png")); plt.close(fig)

# ---- Fig 2: rho vs shift --------------------------------------------------------------------------------------------
def rho(s): c = fourth_cone(s); return np.linalg.norm(c - P3 @ c)/np.linalg.norm(c)
sh = np.arange(0.5, 20.01, 0.5); r = np.array([rho(s) for s in sh])
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(sh, 100*r, color=C4, lw=3.5)
for s, lab in [(3, "Ser180Ala-size\n(3 nm)"), (6, "Carrier-sized\n(6 nm)"), (12, "Large separation\n(12 nm)")]:
    ax.plot(s, 100*rho(s), "o", ms=12, color="k"); ax.annotate(f"{lab}\nρ = {rho(s):.3f}", (s, 100*rho(s)), textcoords="offset points", xytext=(8, -62 if s < 12 else -70), fontsize=14)
ax.set_xlabel("Fourth-cone peak shift from M cone (nm)"); ax.set_ylabel("Fraction outside 3-D space, ρ (%)"); ax.set_ylim(0, 7)
ax.set_title("How much of a fourth cone is usable?", loc="left"); fig.savefig(str(ROOT / "figures" / "fig2_rho_vs_shift.png")); plt.close(fig)

# ---- Fig 3: leak vs signal ------------------------------------------------------------------------------------------
BG = 0.5
def gauss(p, f=25.0): g = np.exp(-0.5*((wl-p)/(f/2.355))**2); return g/g.sum()
P = np.stack([gauss(p) for p in [430, 505, 545, 580, 620]], axis=1)
a4 = fourth_cone(6.0) @ P; A3 = cones_for() @ P
r_ = linprog(-a4, A_eq=A3, b_eq=np.zeros(3), bounds=[(-BG, 1-BG)]*5); wv = r_.x; signal = 100*(a4 @ wv)/(a4.sum()*BG)
obs = sample_observers(2000, np.random.default_rng(1))
leak = np.array([np.abs(cones_for(o) @ P @ wv)/((cones_for(o) @ P).sum(1)*BG) for o in obs])*100
mx = leak.max(1); frac = np.mean(mx > signal)
fig, ax = plt.subplots(figsize=(9, 5))
ax.hist(mx, bins=np.linspace(0, 12, 49), color=GR, alpha=0.75, density=True)
ax.axvline(signal, color=C4, lw=4); ax.text(signal+0.25, ax.get_ylim()[1]*0.9, f"Fourth-cone signal\n{signal:.1f}%", color=C4, fontsize=17, va="top", fontweight="bold")
ax.set_xlabel("Largest L/M/S cone contrast leaked into the stimulus (%)"); ax.set_ylabel("Share of trichromats")
ax.set_xlim(0, 12); ax.set_yticks([]); ax.set_title(f"{100*frac:.0f}% of ordinary trichromats see a bigger leak than the signal", loc="left", fontsize=19)
ax.text(0.97, 0.55, "2,000 virtual observers\n(Asano et al. 2016 variability)", transform=ax.transAxes, ha="right", fontsize=14, color=GR)
fig.savefig(str(ROOT / "figures" / "fig3_leak_vs_signal.png")); plt.close(fig)
print(f"signal {signal:.2f}% ; frac of observers with leak > signal {frac:.2f}; rho(6)={rho(6):.4f}")

# ---- Fig 4/5: detection vs calibration, ECDF -----------------------------------------------------------------------
import json
from scipy.stats import beta
R = json.load(open(ROOT / "data" / "results_step7.json")); cells = {}
for r in R: cells.setdefault((r["cohort"], r["F"]), []).append(r)
def cp(k, n): lo = 0 if k == 0 else beta.ppf(.025, k, n-k+1); hi = 1 if k == n else beta.ppf(.975, k+1, n-k); return lo, hi
def rate(c, F, d): rs = cells[(c, F)]; k = sum(x[d][0] == "tetra" for x in rs); lo, hi = cp(k, len(rs)); return 100*k/len(rs), 100*lo, 100*hi
fig, ax = plt.subplots(figsize=(9, 5.4)); xs = np.array([0.3, 0.75, 1.5]); Fs = [0.2, 0.5, 1.0]
for d, col, lab, mk in [("adaptive", C4, "Adaptive selection", "o"), ("fixed", GR, "Random fixed schedule", "s")]:
    v = np.array([rate("carrier6", F, d) for F in Fs]); ax.errorbar(xs, v[:, 0], yerr=[v[:, 0]-v[:, 1], v[:, 2]-v[:, 0]], color=col, lw=3.2, marker=mk, ms=11, capsize=6, label=lab)
v12 = rate("carrier12", 0.2, "adaptive"); ax.errorbar([0.34], [v12[0]], yerr=[[v12[0]-v12[1]], [v12[2]-v12[0]]], color=C4, marker="*", ms=20, capsize=6, ls="none", label="12 nm carrier (adaptive)")
fa = cp(0, 330)[1]*100
ax.axhspan(0, fa, color=CM, alpha=0.25); ax.annotate(f"0 false calls in 330 trichromats\n(95% bound ≤ {fa:.1f}%)", xy=(0.75, 0.6), xytext=(0.75, 24), color="#1c6b3c", fontsize=15, ha="center", arrowprops=dict(arrowstyle="->", color="#1c6b3c", lw=2))
ax.set_xscale("log"); ax.set_xticks(xs); ax.set_xticklabels(["±0.3", "±0.75", "±1.5"]); ax.minorticks_off()
ax.set_xlabel("How well the observer's M-cone peak is calibrated (nm)"); ax.set_ylabel("Carriers detected (%)"); ax.set_ylim(-2, 128); ax.set_yticks([0, 20, 40, 60, 80, 100])
ax.legend(frameon=False, loc="upper right", ncol=1, fontsize=15); ax.set_title("Detection of carriers vs calibration precision", loc="left", fontsize=20)
fig.savefig(str(ROOT / "figures" / "fig4_detection_vs_calibration.png")); plt.close(fig)

fig, ax = plt.subplots(figsize=(11.5, 5.2)); grid = np.arange(0, 401)
for (c, F, d), col, ls, lab in [(("carrier12", 0.2, "adaptive"), C4, "-", "12 nm, adaptive"), (("carrier6", 0.2, "adaptive"), "#a05a00", "-", "6 nm, adaptive"),
                                (("carrier12", 0.2, "fixed"), GR, "--", "12 nm, fixed"), (("carrier6", 0.2, "fixed"), "#9a9a9a", "--", "6 nm, fixed")]:
    rs = cells[(c, F)]; t = np.array([x[d][1] for x in rs if x[d][0] == "tetra"]); ax.plot(grid, [100*np.sum(t <= g)/len(rs) for g in grid], color=col, ls=ls, lw=3.5, label=lab)
ax.set_xlabel("Number of trials"); ax.set_ylabel("Carriers called (%)"); ax.set_xlim(0, 400); ax.set_ylim(0, 100); ax.legend(frameon=False, loc="center left", bbox_to_anchor=(1.02, 0.5))
ax.set_title("Speed of detection (M peak known to ±0.3 nm)", loc="left"); fig.savefig(str(ROOT / "figures" / "fig5_detection_vs_trials.png")); plt.close(fig)
