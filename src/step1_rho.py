"""Phase 1, Step 1: orthogonal ratio rho vs opsin shift.
Uses the Govardovskii et al. (2000) alpha-band A1 nomogram (+ beta band) for
photopigment absorbance. No lens/macular filtering (pure pigment-level rho)."""
import numpy as np

wl = np.arange(380, 781, 1.0)  # nm grid

def govardovskii_a1(lmax, wl=wl):
    x = lmax / wl
    a, b, c = 69.7, 28, -14.9
    A, B, C = 0.880, 0.922, 1.104   # alpha-band constants
    D = 0.674
    alpha = 1.0 / (np.exp(a*(A - x)) + np.exp(b*(B - x)) + np.exp(c*(C - x)) + D)
    # beta band
    b_beta = -40.5 + 0.195*lmax
    l_beta = 189 + 0.315*lmax
    beta = 0.26*np.exp(-((wl - l_beta)/b_beta)**2)
    return alpha + beta

S_PEAK, M_PEAK, L_PEAK = 420.0, 530.0, 559.0

def unit(v): return v/np.linalg.norm(v)

def rho(shift_nm, base=M_PEAK, shift_from="M"):
    """4th cone = base peak + shift. Returns ||(I-P3)c4|| / ||c4||."""
    cS = govardovskii_a1(S_PEAK); cM = govardovskii_a1(M_PEAK); cL = govardovskii_a1(L_PEAK)
    C3 = np.stack([cS, cM, cL], axis=1)
    P3 = C3 @ np.linalg.inv(C3.T @ C3) @ C3.T
    c4 = govardovskii_a1(base + shift_nm)
    return np.linalg.norm((np.eye(len(wl)) - P3) @ c4) / np.linalg.norm(c4)

if __name__ == "__main__":
    print("Paper's values: 1nm 0.0035 | 3nm 0.0109 | 6nm 0.0228 | 12nm 0.0447\n")
    for label, base in [("shift from M (530)", M_PEAK), ("shift from L (559)", L_PEAK)]:
        print(label)
        for s in [0.5, 1, 3, 6, 12, 20]:
            print(f"  d_lmax={s:5.1f} nm  rho={rho(s, base):.4f}")
