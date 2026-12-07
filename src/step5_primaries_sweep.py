"""Does adding primaries improve observer-robust 4th-cone isolation? (Asano-SD ensemble, Stockman-Rider model)"""
import numpy as np, time
from scipy.optimize import linprog
from ssmodel import *

BG, FWHM, SHIFT, EPS = 0.5, 25.0, 6.0, 0.01
rng = np.random.default_rng(7)
train = np.array([cones_for(o) for o in sample_observers(300, np.random.default_rng(2))])   # N,3,wl
test  = np.array([cones_for(o) for o in sample_observers(1000, np.random.default_rng(1))])
C0 = cones_for(); c4 = fourth_cone(SHIFT)

def gauss(peak):
    p = np.exp(-0.5*((wl-peak)/(FWHM/2.355))**2); return p/p.sum()
def prim(peaks): return np.stack([gauss(p) for p in peaks], axis=1)

def solve(peaks):
    """Worst-case-robust design on training set. Returns (P, w, signal) or None."""
    P = prim(peaks); n = P.shape[1]
    a4 = c4 @ P; bg4 = a4.sum()*BG
    A = train @ P                                   # N,3,n
    bg = A.sum(2)*BG                                # N,3
    G = (A/bg[:,:,None]).reshape(-1, n)
    r = linprog(-a4, A_ub=np.vstack([G, -G]), b_ub=np.full(2*len(G), EPS), bounds=[(-BG,1-BG)]*n)
    if r.status != 0: return None
    return P, r.x, (a4@r.x)/bg4

def heldout_p95(P, w):
    A = test @ P; bg = A.sum(2)*BG
    res = np.abs(A @ w)/bg                          # N,3
    return np.percentile(res.max(1), 95)

print(f"Robust design, eps={100*EPS:.1f}% worst-case on 300 train observers; evaluated on 1000 held-out (6 nm carrier)")
print(" n | even-spaced: signal%  p95 leak%  ratio | best of 120 random sets: signal%  p95 leak%  ratio | peaks")
t0 = time.time()
for n in range(4, 11):
    ev = np.linspace(420, 650, n); out = solve(ev)
    s_ev = (100*out[2], 100*heldout_p95(out[0], out[1])) if out else (np.nan, np.nan)
    best, bestpk = None, None
    for _ in range(120):
        pk = np.sort(rng.uniform(410, 660, n))
        if np.min(np.diff(pk)) < 12: continue
        o = solve(pk)
        if o and (best is None or o[2] > best[2]): best, bestpk = o, pk
    s_b = (100*best[2], 100*heldout_p95(best[0], best[1]))
    print(f"{n:2d} |   {s_ev[0]:6.2f}   {s_ev[1]:6.2f}   {s_ev[0]/s_ev[1]:5.2f} |   {s_b[0]:6.2f}   {s_b[1]:6.2f}   {s_b[0]/s_b[1]:5.2f} | {np.round(bestpk).astype(int).tolist()}")
print(f"({time.time()-t0:.0f}s)")
