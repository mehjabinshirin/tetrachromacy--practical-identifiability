"""Stockman & Rider (2023, Color Res Appl 48:818) continuous CIE-2006 2-deg cone model.
Coefficients transcribed from their Tables 1-2. Individual variation per Asano et al. (2016) Table 5 step-2 SDs."""
import numpy as np

wl = np.arange(380, 781, 1.0)

# (a0, [(a1,b1),...,(a8,b8)], s)
_ABS = {
 "L": (-42.926358, [(-2.039680,75.971783),(57.330821,6.573391),(8.111103,-38.765649),(-21.448345,-5.939747),
        (-3.389620,9.588300),(3.250756,1.441277),(0.396600,-0.711392),(-0.079354,-0.072980)], -0.001655),
 "M": (-210.656885, [(-0.145807,386.731976),(305.471058,5.021838),(6.838622,-208.206234),(-118.489020,-5.762587),
        (-3.797355,55.180346),(19.972851,1.899046),(0.691341,-5.089181),(-0.707069,-0.141993)], 0.000589),
 "S": (207.388095, [(-6.306562,-393.710048),(-315.665060,19.291754),(19.641474,214.221157),(121.858468,-15.182074),
        (-8.677406,-56.759638),(-20.631872,3.693488),(1.048302,5.365662),(0.789878,-0.148036)], 0.000236),
}
_MAC = (3712.203779, [(374.181158,-7007.698964),(-5887.285752,-633.047523),(-716.042904,4386.881125),
        (2882.109266,638.134755),(468.498070,-1653.756739),(-817.124090,-286.403898),(-144.799646,340.336483),
        (115.565280,59.165083),(18.667820,-30.234454),(-5.468375,-4.133506),(-0.504396,0.509417)], 1.005005)
_LENS = (-313.950863, [(-70.321682,585.471973),(471.539586,117.353910),(127.016822,-324.470054),
        (-188.163808,-104.551249),(-68.307849,89.781537),(33.449826,35.272364),(13.652409,-8.756817),
        (-1.282577,-3.512653),(-0.447784,0.042829)], 1.009187)

def _fourier(theta, a0, pairs):
    f = np.full_like(theta, a0)
    for k, (a, b) in enumerate(pairs, 1):
        f += a*np.cos(k*theta) + b*np.sin(k*theta)
    return f

def absorbance(cone, lam, shift_nm=0.0, lmax=None):
    """Linear absorbance (peak 1), template shifted along log-wavelength so peak moves by shift_nm."""
    a0, pairs, s = _ABS[cone]
    lmax0 = {"L": 551.9, "M": 529.8, "S": 416.9}[cone] if lmax is None else lmax
    lam_eff = np.clip(lam * lmax0/(lmax0 + shift_nm), 360, 850)
    theta = np.pi*np.log10(lam_eff/360)/np.log10(850/360)
    return 10**(_fourier(theta, a0, pairs) + s)

def lens_density(lam):
    a0, pairs, d = _LENS
    out = np.zeros_like(lam, dtype=float); m = lam <= 660
    out[m] = _fourier(np.pi*(lam[m]-360)/300, a0, pairs)*d
    return out

def mac_density(lam):
    a0, pairs, d = _MAC
    out = np.zeros_like(lam, dtype=float); m = (lam >= 375) & (lam <= 550)
    out[m] = _fourier(np.pi*(lam[m]-375)/175, a0, pairs)*d
    return out

OD0 = {"L": 0.5, "M": 0.5, "S": 0.4}   # 2-deg peak photopigment OD (CIE)

def cone_energy(cone, lam=wl, shift=0.0, k_lens=1.0, k_mac=1.0, od_scale=1.0):
    """Corneal energy-unit sensitivity (quantal * lambda), peak-normalised."""
    A = absorbance(cone, lam, shift)
    q = (1 - 10**(-OD0[cone]*od_scale*A)) / 10**(k_lens*lens_density(lam) + k_mac*mac_density(lam))
    e = lam*q
    return e/e.max()

def fourth_cone(shift_from_M, lam=wl, k_lens=1.0, k_mac=1.0, od_scale=1.0):
    return cone_energy("M", lam, shift_from_M, k_lens, k_mac, od_scale)

# Asano et al. 2016 Table 5 (step 2): SD of % deviations and nm shifts
SD = dict(lens=18.7, mac=36.5, odL=9.0, odM=9.0, odS=7.4, shL=2.0, shM=1.5, shS=1.3)

def sample_observers(n, rng, scale=1.0):
    P = []
    for _ in range(n):
        P.append(dict(
            k_lens=max(0.1, 1+rng.normal(0, SD["lens"])/100*scale),
            k_mac=max(0.0, 1+rng.normal(0, SD["mac"])/100*scale),
            odL=max(0.2, 1+rng.normal(0, SD["odL"])/100*scale), odM=max(0.2, 1+rng.normal(0, SD["odM"])/100*scale),
            odS=max(0.2, 1+rng.normal(0, SD["odS"])/100*scale),
            shL=rng.normal(0, SD["shL"])*scale, shM=rng.normal(0, SD["shM"])*scale, shS=rng.normal(0, SD["shS"])*scale))
    return P

def cones_for(o=None):
    """3 x len(wl) matrix [S;M;L] for an observer dict (None = nominal standard observer)."""
    if o is None: o = dict(k_lens=1, k_mac=1, odL=1, odM=1, odS=1, shL=0, shM=0, shS=0)
    return np.stack([cone_energy("S", wl, o["shS"], o["k_lens"], o["k_mac"], o["odS"]),
                     cone_energy("M", wl, o["shM"], o["k_lens"], o["k_mac"], o["odM"]),
                     cone_energy("L", wl, o["shL"], o["k_lens"], o["k_mac"], o["odL"])])

if __name__ == "__main__":
    g = np.arange(360, 851, 0.1)
    print("Absorbance peaks (paper: L 551.9, M 529.8, S 416.9):",
          [round(g[np.argmax(absorbance(c, g))],1) for c in "LMS"])
    print("Macular density at 460 nm (target 0.350):", round(float(mac_density(np.array([460.])) [0]),4))
    print("Lens density at 400 nm  (target 1.7649):", round(float(lens_density(np.array([400.]))[0]),4))
    print("Corneal energy peaks (nm):", [int(wl[np.argmax(cone_energy(c))]) for c in "LMS"])
