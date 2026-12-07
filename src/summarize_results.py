"""Turn raw sequential-test outcomes (data/results_step7.json, results_step8.json) into summary tables with exact 95% CIs.
Usage: python src/summarize_results.py   -> writes data/summary_step7.csv, data/summary_step8.csv and prints markdown tables."""
import json, csv, numpy as np
from pathlib import Path
from scipy.stats import beta
ROOT = Path(__file__).resolve().parent.parent
def cp(k, n, a=0.05):
    lo = 0.0 if k == 0 else beta.ppf(a/2, k, n-k+1); hi = 1.0 if k == n else beta.ppf(1-a/2, k+1, n-k); return lo, hi
def stats(rows, get):
    n = len(rows); k = sum(get(r)[0] == "tetra" for r in rows); lo, hi = cp(k, n)
    nt = [get(r)[1] for r in rows if get(r)[0] == "tetra"]
    return n, k, 100*k/n, 100*lo, 100*hi, (np.median(nt) if nt else float("nan")), (np.percentile(nt, 25) if nt else float("nan")), (np.percentile(nt, 75) if nt else float("nan"))
out7 = []; R7 = json.load(open(ROOT/"data"/"results_step7.json")); cells = {}
for r in R7: cells.setdefault((r["cohort"], r["F"]), []).append(r)
for (c, F), rs in sorted(cells.items()):
    for d in ["adaptive", "fixed"]:
        n, k, pct, lo, hi, med, q1, q3 = stats(rs, lambda r: r[d]); out7.append([c, F, d, n, k, round(pct,1), round(lo,1), round(hi,1), med, q1, q3])
hdr = ["cohort", "calibration_f_SD", "design", "n_observers", "called_tetra", "pct_called", "ci95_lo", "ci95_hi", "median_trials_if_called", "q1_trials", "q3_trials"]
with open(ROOT/"data"/"summary_step7.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(hdr); w.writerows(out7)
out8 = []; R8 = json.load(open(ROOT/"data"/"results_step8.json")); cells8 = {}
for r in R8: cells8.setdefault((r["cohort"], r["bias_nm"], r["fop"], r["fpre"]), []).append(r)
for key, rs in sorted(cells8.items()):
    n, k, pct, lo, hi, med, q1, q3 = stats(rs, lambda r: (r["dec"], r["n"])); out8.append(list(key) + [n, k, round(pct,1), round(lo,1), round(hi,1), med])
with open(ROOT/"data"/"summary_step8.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cohort", "m_peak_bias_nm", "f_opsin_peaks", "f_prereceptoral", "n_observers", "called_tetra", "pct_called", "ci95_lo", "ci95_hi", "median_trials_if_called"]); w.writerows(out8)
print("STEP 7 (sequential test, calibrated priors)"); print("| cohort | f | design | n | called tetra | % [95% CI] | median trials (IQR) |\n|---|---|---|---|---|---|---|")
for r in out7: print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} [{r[6]}-{r[7]}] | {'-' if np.isnan(r[8]) else f'{r[8]:.0f} ({r[9]:.0f}-{r[10]:.0f})'} |")
print("\nSTEP 8 (calibration bias / precision split, adaptive design)"); print("| cohort | M bias nm | f opsin | f pre | n | called | % [95% CI] | median trials |\n|---|---|---|---|---|---|---|---|")
for r in out8: print(f"| {r[0]} | {r[1]:+.2f} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} [{r[7]}-{r[8]}] | {'-' if np.isnan(r[9]) else f'{r[9]:.0f}'} |")
