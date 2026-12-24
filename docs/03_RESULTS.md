# 3. Results: every table, with its source

All numbers below were regenerated from the files in `data/` and `data/logs/`. Settings unless stated: Set C primaries (430, 505, 545, 580, 620 nm, FWHM 25 nm),
Stockman & Rider cone model, Asano et al. (2016) variability, assumed noise 0.5 % (L, M, fourth) and 1.5 % (S).

## 3.1 Orthogonal ratio rho (`data/logs/step4_real_model.txt`)

| fourth-cone shift from M | rho (this model) | rho in the draft paper |
|---|---|---|
| 1 nm | 0.0066 | 0.0035 |
| 3 nm | 0.0189 | 0.0109 |
| 6 nm | 0.0346 | 0.0228 |
| 12 nm | 0.0562 | 0.0447 |

rho rises then flattens (about 0.064 near 18 nm for shifts toward L; `figures/fig2_rho_vs_shift.png`). The draft's values grew almost linearly and are not reproduced.
The earlier Govardovskii-template run (`step1_rho_govardovskii.txt`; no filtering) gave 0.0048 / 0.0134 / 0.0237 / 0.0352 and is superseded.

## 3.2 Maximum fourth-cone contrast with L, M, S silent for the nominal observer (`step4_real_model.txt`, 25 nm primaries)

| primary set (peaks, nm) | 3 nm | 6 nm | 12 nm |
|---|---|---|---|
| A (450, 505, 530, 560, 620) | 1.29 % | 2.35 % | 3.83 % |
| B (430, 490, 540, 590, 640) | 1.33 % | 2.44 % | 3.93 % |
| **C (430, 505, 545, 580, 620)** | **1.56 %** | **2.82 %** | **4.45 %** |

The draft paper reported 0.07 to 0.13 %; its contrast definition is not stated.

## 3.3 Leak into L, M, S for a stimulus designed for the nominal observer (`step4_real_model.txt`, Set B, 6 nm; and `figures/fig3`, Set C)

* Set B (signal 2.44 %): residual cone contrast in 1,000 Asano-SD trichromats, median / 95th percentile: S 2.64 / 7.92 %, M 2.24 / 6.77 %, L 1.18 / 3.67 %. **75 %** of observers have a residual larger than the signal.
* Set C (signal 2.82 %), 2,000 observers, largest of the three residuals: **45 %** exceed the signal (`make_figs_a.py`, figure 3).

## 3.4 Ensemble-robust design cannot raise the signal-to-leak ratio (`step4_real_model.txt`)

| allowed worst-case leak | fourth-cone contrast | held-out leak 50th / 95th pct | ratio signal / 95th |
|---|---|---|---|
| 0.5 % | 0.56 % | 0.43 / 0.48 | 1.18 |
| 1.0 % | 1.13 % | 0.86 / 0.96 | 1.18 |
| 2.0 % | 2.24 % | 1.74 / 1.92 | 1.16 |
| 5.0 % | 5.24 % | 4.73 / 4.91 | 1.07 |

## 3.5 More primaries (`step5_primaries_sweep.txt`; robust design, eps = 1 %, 6 nm carrier, 300 training / 1,000 held-out observers)

| primaries | even spacing: signal / p95 leak / ratio | best of 120 random sets: ratio |
|---|---|---|
| 4 | 1.00 / 1.00 / 1.00 | 1.16 |
| 5 | 1.11 / 0.90 / 1.23 | 1.13 |
| 6 | 1.10 / 0.93 / 1.19 | 1.17 |
| 7 | 1.12 / 0.90 / 1.24 | 1.28 |
| 8 | 1.13 / 0.89 / 1.28 | 1.31 |
| 9 | 1.15 / 0.89 / 1.30 | 1.26 |
| 10 | 1.15 / 0.90 / 1.28 | 1.26 |

## 3.6 Information gap between a carrier and its best trichromat mimic (uncalibrated)

Mean KL per trial (nats) and implied trials to BF 100 under uniform stimulus use; last column is the optimistic best-single-stimulus bound.

| stimulus set | observer | mean KL | trials (uniform) | best-stimulus KL | trials (best) | log file |
|---|---|---|---|---|---|---|
| nominal plane, 5 primaries | strong 6 nm | 0.0004 | about 10,700 | 0.0000 (rounded) | - | `diag_nominal_plane_5primaries.txt` |
| nominal plane, 7 primaries | strong 6 nm | 0.0006 | about 8,000 | 0.0011 | about 4,200 | `diag_nominal_plane_7primaries.txt` |
| match-range planes 0-12 nm | strong 6 nm | 0.0010 | about 4,500 | 0.0054 | about 850 | `diag_matchrange_variable_strong6.txt` |
| match-range planes 0-15 nm | 3 nm (g=1) | 0.0017 | about 2,700 | 0.0145 | about 320 | `diag_carrier3_9.txt` |
| match-range planes 0-15 nm | 9 nm | 0.0012 | about 3,700 | 0.0083 | about 550 | `diag_carrier3_9.txt` |
| match-range planes 0-15 nm | 12 nm | 0.0022 | about 2,100 | 0.0258 | about 180 | `diag_carrier12_15.txt` |
| match-range planes 0-15 nm | 15 nm | 0.0023 | about 2,000 | 0.0273 | about 170 | `diag_carrier12_15.txt` |

Trichromat controls (truth = trichromat): about 0.0001 nats per trial, as expected for observers that a trichromat can imitate. Three observers per row; the 3 nm result is better than 6 nm, which is not physically sensible, so treat the shape as noisy.
Earlier exploratory runs with more optimiser effort gave 0.0006 (about 7,700 trials) for the 5-primary nominal plane; the logged value is 0.0004. The conclusion (thousands of trials) is the same.

## 3.7 Information gap versus calibration precision (`calib_carrier3/6/12.txt`; 8 observers each)

Trials to BF 100: uniform stimuli / best single stimulus. f = calibration error in population SDs (f = 3 is roughly uncalibrated; M-peak error = 1.5 x f nm).

| f | M peak known to | 3 nm carrier | 6 nm carrier | 12 nm carrier |
|---|---|---|---|---|
| 3 | +-4.5 nm | 3,080 / 364 | 7,320 / 819 | 4,330 / 307 |
| 1 | +-1.5 nm | 2,564 / 248 | 2,151 / 132 | 479 / 41 |
| 0.5 | +-0.75 nm | 2,161 / 162 | 1,157 / 91 | 305 / 28 |
| 0.2 | +-0.3 nm | 1,434 / 102 | 604 / 41 | 188 / 16 |
| 0.1 | +-0.15 nm | 920 / 73 | 437 / 30 | 160 / 14 |
| 0.05 | +-0.08 nm | 680 / 62 | 353 / 27 | 143 / 14 |

## 3.8 Sequential Bayesian test (`data/summary_step7.csv`; adaptive vs fixed; decision at BF 100; max 400 trials)

Median trials counts only observers who were called tetrachromat. Intervals are exact 95 % (Clopper-Pearson). f is the calibration error in population SDs.

| cohort | f | design | n | called tetra | % [95% CI] | median trials (IQR) |
|---|---|---|---|---|---|---|
| carrier12 | 0.2 | adaptive | 100 | 90 | 90.0 [82.4-95.1] | 25 (15-47) |
| carrier12 | 0.2 | fixed | 100 | 55 | 55.0 [44.7-65.0] | 230 (170-315) |
| carrier6 | 0.2 | adaptive | 100 | 88 | 88.0 [80.0-93.6] | 60 (31-116) |
| carrier6 | 0.2 | fixed | 100 | 13 | 13.0 [7.1-21.2] | 252 (239-335) |
| carrier6 | 0.5 | adaptive | 100 | 70 | 70.0 [60.0-78.8] | 125 (82-197) |
| carrier6 | 0.5 | fixed | 100 | 3 | 3.0 [0.6-8.5] | 306 (272-314) |
| carrier6 | 1.0 | adaptive | 100 | 40 | 40.0 [30.3-50.3] | 226 (165-281) |
| carrier6 | 1.0 | fixed | 100 | 3 | 3.0 [0.6-8.5] | 340 (340-346) |
| lowgain | 0.2 | adaptive | 70 | 0 | 0.0 [0.0-5.1] | - |
| lowgain | 0.2 | fixed | 70 | 0 | 0.0 [0.0-5.1] | - |
| pooled | 0.2 | adaptive | 110 | 27 | 24.5 [16.8-33.7] | 153 (52-262) |
| pooled | 0.2 | fixed | 110 | 0 | 0.0 [0.0-3.3] | - |
| variable | 0.2 | adaptive | 330 | 0 | 0.0 [0.0-1.1] | - |
| variable | 0.2 | fixed | 330 | 0 | 0.0 [0.0-1.1] | - |
| variable | 0.5 | adaptive | 130 | 0 | 0.0 [0.0-2.8] | - |
| variable | 0.5 | fixed | 130 | 0 | 0.0 [0.0-2.8] | - |
| variable | 1.0 | adaptive | 130 | 0 | 0.0 [0.0-2.8] | - |
| variable | 1.0 | fixed | 130 | 0 | 0.0 [0.0-2.8] | - |

Not-called observers are either undecided at 400 trials or (rarely) called trichromat; "no fourth cone" is almost never confirmed because the carrier model nests the trichromat model.

## 3.9 Calibration bias and precision split (`data/summary_step8.csv`; adaptive; 40 observers per cell)

| cohort | M bias nm | f opsin | f pre | n | called | % [95% CI] | median trials |
|---|---|---|---|---|---|---|---|
| carrier6 | -1.50 | 0.2 | 0.2 | 40 | 33 | 82.5 [67.2-92.7] | 29 |
| carrier6 | -0.75 | 0.2 | 0.2 | 40 | 36 | 90.0 [76.3-97.2] | 48 |
| carrier6 | -0.30 | 0.2 | 0.2 | 40 | 33 | 82.5 [67.2-92.7] | 49 |
| carrier6 | +0.00 | 0.2 | 1.0 | 40 | 24 | 60.0 [43.3-75.1] | 186 |
| carrier6 | +0.00 | 1.0 | 0.2 | 40 | 27 | 67.5 [50.9-81.4] | 215 |
| carrier6 | +0.30 | 0.2 | 0.2 | 40 | 29 | 72.5 [56.1-85.4] | 48 |
| carrier6 | +0.75 | 0.2 | 0.2 | 40 | 32 | 80.0 [64.4-90.9] | 70 |
| carrier6 | +1.50 | 0.2 | 0.2 | 40 | 29 | 72.5 [56.1-85.4] | 53 |
| carrier6 | +3.00 | 0.2 | 0.2 | 40 | 33 | 82.5 [67.2-92.7] | 99 |
| variable | -1.50 | 0.2 | 0.2 | 40 | 1 | 2.5 [0.1-13.2] | 134 |
| variable | +1.50 | 0.2 | 0.2 | 40 | 1 | 2.5 [0.1-13.2] | 31 |
| variable | +3.00 | 0.2 | 0.2 | 40 | 15 | 37.5 [22.7-54.2] | 192 |

Rows with bias +0.00 and f opsin / f pre = (0.2, 1.0) or (1.0, 0.2) are the precision-split experiment; baseline for 6 nm carriers with both at 0.2 is 88 % (n = 100, from step 7).

## 3.10 Summary of what the results support

1. A fourth cone 3 to 12 nm from M has 2 to 6 % of its norm outside normal cone space and can receive at most about 1.6 to 4.5 % contrast through 5 primaries.
2. Normal observer variability makes a stimulus designed for the average eye leak into L, M and S by an amount comparable to or larger than that signal, for 45 to 75 % of trichromats.
3. Neither robust design nor more primaries removes this; a trichromat with a slightly displaced M cone can imitate a carrier (about 0.0004 to 0.0023 nats per trial: thousands of trials).
4. Knowing the observer's own parameters (all 8 parameters to +-0.2 SD, about +-0.3 nm on the M peak) and choosing stimuli adaptively makes detection feasible in simulation: 88 to 90 % sensitivity, about 25 to 60 trials median,
   0 false calls in 330 trichromats.
5. The method is sensitive to systematic calibration bias (false calls 38 % at a 3 nm bias), cannot detect low-gain carriers, and flags observers whose fourth cone is pooled into three channels.

## Notes added after re-running (24 December 2026)

* Trichromats are not positively cleared at +-0.3 nm: all 330 reached 400 trials undecided.
* The 4,500 to 10,700 trial range is for a 6 nm carrier across three stimulus sets (median of 3 observers each). It is not a spread across observers.
* The main run and the ROC run use different seeds, so different virtual observers and prior samples (88 % vs 82 %, 90 % vs 93 %).
