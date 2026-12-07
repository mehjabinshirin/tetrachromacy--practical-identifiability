"""Illustration: how much do NORMAL differences in lens density and macular pigment change the light reaching the cones, by wavelength?
Uses the Stockman & Rider (2023) lens and macular density model and the Asano et al. (2016) SDs (lens 18.7 %, macular pigment 36.5 %).
This is an optics-only illustration (no neural effects, no specific display); it is NOT a model of Alzheimer's disease."""
import numpy as np
from ssmodel import lens_density, mac_density, SD
lams = np.array([440., 460., 480., 520., 560., 620.])
Dl, Dm = lens_density(lams), mac_density(lams)
print("wavelength (nm):            ", " ".join(f"{int(l):>6d}" for l in lams))
print("nominal lens density:       ", " ".join(f"{d:6.3f}" for d in Dl))
print("nominal macular density:    ", " ".join(f"{d:6.3f}" for d in Dm))
def trans(kl, km): return 10**-(kl*Dl + km*Dm)
nom = trans(1, 1)
print("\nchange in light reaching the cones vs the standard observer (2-degree central field):")
for label, kl, km in [("lens +1 SD (x1.187)", 1+SD["lens"]/100, 1), ("lens -1 SD (x0.813)", 1-SD["lens"]/100, 1),
                      ("macular +1 SD (x1.365)", 1, 1+SD["mac"]/100), ("macular -1 SD (x0.635)", 1, 1-SD["mac"]/100),
                      ("lens +1 SD and macular +1 SD", 1+SD["lens"]/100, 1+SD["mac"]/100), ("lens +2 SD and macular +2 SD", 1+2*SD["lens"]/100, 1+2*SD["mac"]/100)]:
    print(f"{label:30s}", " ".join(f"{100*(r-1):+6.1f}%" for r in trans(kl, km)/nom))
