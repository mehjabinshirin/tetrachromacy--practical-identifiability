from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
C4, GR = "#e08a00", "#666666"
steps = [("1  Sample virtual observers", "lens, macular pigment, peak shifts,\npigment density (Asano et al. 2016)"),
         ("2  Build stimuli", "5 narrow-band primaries; planes silent for\nassumed M-cone shifts of 0–12 nm"),
         ("3  Simulate trials", "3-interval oddity task, ideal observer,\nassumed noise"),
         ("4  Compare two models", "calibrated trichromat vs the same\ntrichromat plus a fourth cone (Bayes factor)"),
         ("5  Choose the next stimulus and decide", "adaptive (information gain); stop at\nBayes factor ≥ 100 or 400 trials")]
H, G = 1.5, 0.5
fig, ax = plt.subplots(figsize=(7.4, 9.4)); ax.axis("off"); ax.set_xlim(0, 7.4); ax.set_ylim(0, len(steps)*(H+G))
for i, (h, b) in enumerate(steps):
    y = (len(steps)-1-i)*(H+G)+G/2
    ax.add_patch(FancyBboxPatch((0.2, y), 7.0, H, boxstyle="round,pad=0.03,rounding_size=0.12", fc="#ffe4b0" if i == 3 else "#fdf3df", ec=C4, lw=2.5))
    ax.text(3.7, y+H*0.72, h, ha="center", va="center", fontsize=17, fontweight="bold"); ax.text(3.7, y+H*0.30, b, ha="center", va="center", fontsize=14.5)
    if i < len(steps)-1: ax.add_patch(FancyArrowPatch((3.7, y-0.02), (3.7, y-G+0.05), arrowstyle="-|>", mutation_scale=30, color=GR, lw=2.8))
fig.savefig(str(ROOT / "figures" / "fig7_pipeline.png"), dpi=300, bbox_inches="tight")
