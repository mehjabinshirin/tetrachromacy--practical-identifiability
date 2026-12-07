"""Sanity checks of the cone model against published reference values and basic invariants. Run: python tests/test_model.py"""
import sys, os
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
os.environ.setdefault("PLANES", "0,3,6,9,12"); os.environ.setdefault("PEAKS", "430,505,545,580,620")
import numpy as np
from ssmodel import absorbance, mac_density, lens_density, cones_for, fourth_cone, wl

def test_absorbance_peaks():           # Stockman & Rider (2023): L 551.9, M 529.8, S ~417 nm
    g = np.arange(360, 851, 0.1)
    for cone, target in [("L", 551.9), ("M", 529.8), ("S", 416.9)]:
        assert abs(g[np.argmax(absorbance(cone, g))] - target) < 0.3, cone

def test_prereceptoral_anchors():      # published anchor values
    assert abs(float(mac_density(np.array([460.]))[0]) - 0.350) < 1e-3
    assert abs(float(lens_density(np.array([400.]))[0]) - 1.7649) < 1e-3

def test_rho_matches_reported_value():
    C3 = cones_for().T; P3 = C3 @ np.linalg.inv(C3.T @ C3) @ C3.T; c4 = fourth_cone(6.0)
    rho = np.linalg.norm(c4 - P3 @ c4) / np.linalg.norm(c4)
    assert abs(rho - 0.0346) < 5e-4, rho

def test_chance_level_psychometric():  # 3AFC with d'=0 must give 1/3 correct
    from step6_multimodulation import pcorr
    assert abs(float(pcorr(0.0)) - 1/3) < 1e-3 and float(pcorr(40.0)) > 0.999

def test_nominal_stimulus_is_silent_for_nominal_observer():
    from step6_multimodulation import contrasts, STIM, NP
    nominal = dict(k_lens=1, k_mac=1, odL=1, odM=1, odS=1, shL=0, shM=0, shS=0)
    L, f = contrasts(nominal)
    plane0 = [i for i in range(len(STIM)) if i < 12]    # first plane = silent for the nominal (0 nm) triple
    assert np.abs(L[plane0]).max() < 1e-9

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"): fn(); print("PASS", name)
