"""Phase 1, Step 2: max fourth-cone Weber contrast deliverable by a 5-primary
set while holding L, M, S exactly constant (silent substitution), via LP.
Background = primaries at fraction BG of max drive. Drive limits [0,1]."""
import numpy as np
from scipy.optimize import linprog
from step1_rho import govardovskii_a1, wl, S_PEAK, M_PEAK, L_PEAK

def primary(peak, fwhm):
    sig = max(fwhm, 1.0) / 2.355
    p = np.exp(-0.5*((wl - peak)/sig)**2)
    return p / p.sum()

SETS = {"A": [450,505,530,560,620], "B": [430,490,540,590,640], "C": [430,505,545,580,620]}

def max_contrast(peaks, fwhm, shift, base=M_PEAK, BG=0.5):
    P = np.stack([primary(p, fwhm) for p in peaks], axis=1)          # wl x 5
    C3 = np.stack([govardovskii_a1(S_PEAK), govardovskii_a1(M_PEAK), govardovskii_a1(L_PEAK)])  # 3 x wl
    c4 = govardovskii_a1(base + shift)
    A3 = C3 @ P                         # 3x5 cone catches per unit drive
    a4 = c4 @ P                         # 5   4th-cone catch per unit drive
    bg4 = a4 @ (BG*np.ones(5))
    # maximize a4.w  s.t. A3 w = 0, -BG<=w<=1-BG
    res = linprog(-a4, A_eq=A3, b_eq=np.zeros(3), bounds=[(-BG, 1-BG)]*5)
    cond = np.linalg.cond(np.vstack([A3, a4]))   # 4x5 condition number
    return (-res.fun)/bg4, cond

if __name__ == "__main__":
    print("Max 4th-cone Weber contrast (%), L/M/S held exactly fixed; background 50% drive")
    print("Targets from paper: strong threshold 0.87%, low-gain 3.31%\n")
    for fwhm in [10, 25]:
        print(f"Primary FWHM = {fwhm} nm")
        print("  set  | " + " | ".join(f"shift {s:>2} nm" for s in [3, 6, 12]) + " | cond(4x5) @6nm")
        for name, pk in SETS.items():
            row = [max_contrast(pk, fwhm, s) for s in [3, 6, 12]]
            print(f"  {name}    | " + " | ".join(f"{100*r[0]:9.2f}%" for r in row) + f" | {row[1][1]:.3g}")
        print()
