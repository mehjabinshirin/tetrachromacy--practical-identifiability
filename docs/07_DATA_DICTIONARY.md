# 7. Data dictionary and reproducibility notes

## Raw data

### `data/results_step7.json`  (sequential test with calibrated priors)
List of one record per virtual observer:
```
{"cohort": "carrier6", "F": 0.2,
 "fixed":    ["tetra" | "tri" | "undecided", n_trials_at_decision, log10_bayes_factor_at_end],
 "adaptive": ["...", n, lbf]}
```
`cohort`: variable | pooled | lowgain | carrier6 | carrier12. `F`: calibration error in population SDs. A record is the final state when the observer
was called or the 400-trial cap was reached. 1,170 records in total.

### `data/results_step8.json`  (bias / precision-split sensitivity; adaptive design only)
```
{"cohort": "carrier6", "bias_nm": 1.5, "fop": 0.2, "fpre": 0.2, "dec": "tetra", "n": 53, "lbf": 2.0}
```
`bias_nm`: systematic offset added to the M-peak calibration estimate (nm). `fop`: calibration error (SD units) of the three opsin-peak parameters. `fpre`: of lens, macular, and three optical-density parameters. 480 records.

### `data/results_step9_roc.json`  (ROC data)
```
{"cohort": "carrier6", "F": 0.2, "adaptive": [max_log10_BF, n_trials_run], "fixed": [max_log10_BF, n_trials_run]}
```
Decision statistic = the maximum log10 Bayes factor reached within 400 trials (runs stop early above 4). Sweeping a threshold gives the ROC. Cohorts: variable (trichromat controls; F 0.2: 330, F 0.5: 130), carrier6 (F 0.2: 100, F 0.5: 60), carrier12 (F 0.2: 100). `src/make_fig8_9.py` draws the figure.

### Summaries
* `data/summary_step7.csv`, `data/summary_step8.csv`: per-cell counts, rates, exact 95 % CIs, median (and quartile) trials among called observers. Columns are listed in the CSV headers; produced by `src/summarize_results.py`.
* `data/logs/*.txt`: console output of each analysis; `data/logs/summary_tables.md` is the table text used in `docs/03_RESULTS.md`.

## Seeds and exact reproducibility

* Steps 1-5, the information-gap diagnostics, and figure scripts are deterministic (fixed seeds) and reproduce the logs exactly.
* Sequential tests are seeded per run; seeds are in `run_all.sh`. The cells carrier6 at +0.3, -0.3 and +0.75 nm of bias in step 8 were originally run with an unrecorded random seed from 81 to 85; `run_all.sh` lists seeds 81, 82 and 83 for them,
  so re-running those three cells will give similar but not identical outcomes.
* The sequential runs **append** to the JSON files. Move the shipped JSON aside (or write to a different folder) before re-running, or counts will double.
* Software used: Python 3.12, numpy 2.5, scipy 1.18, matplotlib 3.11 (LaTeX for the poster: TeX Live with `tikzposter`).

## Environment variables (stimulus configuration)
* `PEAKS`: comma-separated primary peak wavelengths in nm (default Set C: 430,505,545,580,620).
* `PLANES`: comma-separated assumed M-cone shifts (nm) defining the silent planes (default `0`; the main analyses use `0,3,6,9,12`).
* `COHORTS`: (diagnostic scripts) comma-separated cohort names.
