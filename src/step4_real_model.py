"""Re-run Steps 1-3 on the Stockman-Rider CIE-2006 model with Asano (2016) population SDs."""
import numpy as np
from scipy.optimize import linprog
from ssmodel import *

BG = 0.5
def gauss(peak, fwhm):
    p = np.exp(-0.5*((wl-peak)/(fwhm/2.355))**2); return p/p.sum()
SETS = {"A":[450,505,530,560,620], "B":[430,490,540,590,640], "C":[430,505,545,580,620]}

# --- Step 1: rho with real corneal fundamentals (4th cone = M template shifted toward L) ---
def rho(shift):
    C3 = cones_for().T                      # wl x 3
    P3 = C3 @ np.linalg.inv(C3.T@C3) @ C3.T
    c4 = fourth_cone(shift)
    return np.linalg.norm(c4 - P3@c4)/np.linalg.norm(c4)
print("rho (Stockman-Rider corneal fundamentals) vs paper")
for s, pap in [(1,.0035),(3,.0109),(6,.0228),(12,.0447)]:
    print(f"  shift {s:>2} nm: {rho(s):.4f}   paper {pap}")

# --- Step 2: max 4th-cone contrast, LMS silent for the nominal observer ---
def design(peaks, fwhm, shift, obs=None, eps=None):
    P = np.stack([gauss(p, fwhm) for p in peaks], axis=1)
    a4 = fourth_cone(shift) @ P; bg4 = a4.sum()*BG
    A3 = cones_for() @ P
    if eps is None:
        r = linprog(-a4, A_eq=A3, b_eq=np.zeros(3), bounds=[(-BG,1-BG)]*5)
    else:
        Aub, bub = [], []
        for o in obs:
            Ao = cones_for(o) @ P; bg = Ao.sum(1)*BG
            for k in range(3): Aub += [Ao[k]/bg[k], -Ao[k]/bg[k]]; bub += [eps, eps]
        r = linprog(-a4, A_ub=np.array(Aub), b_ub=np.array(bub), bounds=[(-BG,1-BG)]*5)
    return P, r.x, (a4@r.x)/bg4

def residuals(P, w, obs):
    return 100*np.array([np.abs(cones_for(o)@P@w)/((cones_for(o)@P).sum(1)*BG) for o in obs])

print("\nMax 4th-cone contrast (%), LMS exactly silent for nominal observer, FWHM 25 nm")
for name, pk in SETS.items():
    print(f"  Set {name}: " + "  ".join(f"{s}nm: {100*design(pk,25,s)[2]:.2f}%" for s in (3,6,12)))

# --- Step 3: variable trichromats ---
rng = np.random.default_rng(1)
test = sample_observers(1000, rng); train = sample_observers(300, np.random.default_rng(2))
pk, shift = SETS["B"], 6
P, w, c4c = design(pk, 25, shift)
R = residuals(P, w, test)
print(f"\nSet B, 6 nm carrier, nominal-observer design: 4th-cone signal {100*c4c:.2f}%")
print("Residual cone contrast in 1000 Asano-SD trichromats (%), median / 95th:")
for k, n in enumerate("SML"): print(f"  {n}: {np.median(R[:,k]):.2f} / {np.percentile(R[:,k],95):.2f}")
print(f"  fraction with max-cone residual > 4th-cone signal: {np.mean(R.max(1)>100*c4c):.2f}")

print("\nEnsemble-robust design (worst-case over 300 training observers), evaluated on 1000 held-out:")
print("  eps%  4th-cone%  held-out residual 50th/95th pct (max over S,M,L)  ratio signal/95th")
for eps in [0.005, 0.01, 0.02, 0.05]:
    Pr, wr, cr = design(pk, 25, shift, train, eps)
    Rr = residuals(Pr, wr, test).max(1)
    print(f"  {100*eps:4.1f}  {100*cr:7.2f}    {np.median(Rr):6.2f} / {np.percentile(Rr,95):6.2f}                  {100*cr/np.percentile(Rr,95):.2f}")
