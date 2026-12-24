# How many trials separate a tetrachromat from a trichromat?

**Observer calibration and adaptive Bayesian selection in a computational model of human tetrachromacy**

A simulation study of whether a fourth cone class (as may occur in female carriers of anomalous trichromacy) can be detected
behaviourally, given the normal person-to-person variation in lens density, macular pigment and cone peak wavelength.
Poster for the Annual Nepal AI School (ANAIS) 2026. *Status: preliminary simulation study; not peer reviewed; no human data.*

**Poster:** `poster/ANAIS2026_poster_v6.pdf` (editable version: `ANAIS2026_poster_v6.pptx`, edited by hand). `build_poster_v3.js` regenerates only the older v3 poster.

## Headline results (all numbers regenerate from this repo)

| Question | Answer (under the model's assumptions) | Where |
|---|---|---|
| How much of a fourth cone lies outside 3-D cone space? | rho = 0.035 of its norm for a 6 nm shift (0.019 at 3 nm, 0.056 at 12 nm) | `data/logs/step4_real_model.txt` |
| How much fourth-cone contrast can 5 primaries deliver while L, M, S stay silent (nominal observer)? | 2.8 % (6 nm carrier, best primary set); 4.5 % at 12 nm | same |
| Do ordinary trichromats leak more than that? | 45 % of simulated trichromats leak more than the signal (best set) | `figures/fig3_leak_vs_signal.png` |
| Can a robust single stimulus fix it? | No: signal-to-leak ratio stays about 1.1 to 1.3 for 4 to 10 primaries | `data/logs/step5_primaries_sweep.txt` |
| Can a trichromat imitate a carrier? | Without calibration, almost perfectly: 0.0004 to 0.0010 nats/trial, i.e. thousands of trials | `data/logs/diag_*.txt` |
| What if all 8 observer parameters are calibrated to +-0.2 SD (M peak +-0.3 nm) and stimuli are chosen adaptively? | 88 % of 6 nm carriers detected (95 % CI 80 to 94) in a median of 60 trials; 90 % of 12 nm carriers in 25 trials | `data/summary_step7.csv` |
| Same, with a random fixed schedule? | 13 % and 55 % | same |
| False alarms? | 0 of 330 trichromats (95 % upper bound 1.1 %); all 330 were still undecided at 400 trials | same |
| ROC of the sequential test? | AUC 0.984 (6 nm) and 0.996 (12 nm) with adaptive selection vs 0.887 for a random schedule (independent run, 100 carriers, 330 trichromats) | `data/results_step9_roc.json`, `figures/fig8_roc.png` |
| What breaks it? | M-peak calibration bias of 3 nm gives 38 % false calls (15 of 40); low-gain carriers are never detected; 24.5 % of "pooled" four-cone controls are flagged | `data/summary_step8.csv` |

## Repository map

```
src/            code (run from the repo root; see run_all.sh)
  ssmodel.py              CIE-2006 cone model (Stockman & Rider 2023) + Asano et al. (2016) observer variability   <- core
  step4_real_model.py     rho, null-space contrast, leak vs signal, robust design on the real model                  <- current
  step5_primaries_sweep.py   does adding primaries help robust single-stimulus design?                               <- current
  step6_multimodulation.py   stimulus planes, response model, Bayesian model comparison engine (imported by others)  <- current
  diag_identifiability.py    information gap between a carrier and its best trichromat mimic                         <- current
  calib_test.py              same, as a function of calibration precision                                           <- current
  step7_sequential.py        sequential Bayesian test with calibrated priors (main results)                          <- current
  step8_bias.py              calibration bias and precision-split sensitivity                                        <- current
  step9_roc.py               ROC data: decision statistic = max log10 Bayes factor within 400 trials (adaptive and random schedules)
  summarize_results.py       raw outcomes -> tables with exact confidence intervals
  optics_confound_demo.py    lens/macular variation by wavelength (illustration for colour tests in ageing)
  make_figs_a.py, make_fig6.py, make_fig7.py, make_fig8_9.py   poster figures (fig8 = ROC, fig9 = cone-mosaic schematic)
  step1_rho.py, step2_nullspace_contrast.py, step3_observers.py   EXPLORATORY, SUPERSEDED (placeholder templates; kept for the record)
data/
  results_step7.json, results_step8.json   raw per-observer outcomes (decision, trials, log10 Bayes factor)
  summary_step7.csv, summary_step8.csv     summary tables with 95 % CIs
  logs/                                    console output of every analysis (the source of every number in docs/)
figures/        seven poster figures (PNG, 300 dpi)
poster/         ANAIS2026_poster_v3.pptx (editable A0 poster; build_poster_v3.js regenerates it), its PDF, the repository QR code, and the earlier LaTeX poster.tex/pdf
docs/           project story, methods, results, limitations, presentation guide, learning guide, data dictionary
tests/          model sanity checks against published reference values
```

## Quick start

```bash
pip install -r requirements.txt        # tested with Python 3.12, numpy 2.5, scipy 1.18, matplotlib 3.11
python tests/test_model.py             # 5 checks against published values
bash run_all.sh fast                   # steps 1-5 (about 1 minute)
python src/summarize_results.py        # tables from the shipped raw data
python src/make_figs_a.py              # regenerate figures 1-5 from the shipped data
```

To rebuild the poster: `cd poster && pdflatex poster.tex` (needs TeX Live with `tikzposter`; run twice).

`bash run_all.sh bounds` (about 15 min) regenerates the information-gap diagnostics. `bash run_all.sh sequential` (about 1 hour)
re-runs the sequential tests; **it appends to `data/results_step*.json`, so move the shipped files aside first** or you will double the counts.
The sequential runs use fixed seeds except three carrier cells in step 8 (see `docs/07_DATA_DICTIONARY.md`).

## Read next

1. `docs/01_PROJECT_STORY.md` - what was done, in order, including mistakes and corrections.
2. `docs/02_METHODS.md` - every model equation and parameter.
3. `docs/03_RESULTS.md` - every result table, with the log file it came from.
4. `docs/04_ASSUMPTIONS_AND_LIMITATIONS.md` - what would change the conclusions.
5. `docs/05_PRESENTATION_GUIDE.md` - scripts, cheat-sheet of numbers, anticipated questions.
6. `docs/06_LEARNING_GUIDE.md` - the concepts, from first principles, with exercises.
7. `docs/08_RELATED_WORK_AND_NOVELTY.md` - prior work found so far and what can (and cannot) be claimed as new.
8. `docs/09_FACT_CHECK_OF_DRAFT_POSTER_TEXT.md` - corrections to wording and numbers in draft poster text.

## Important caveats

* Simulation only. No participant data. The observer is ideal and the noise levels are assumptions.
* Calibration is assumed to exist, to be unbiased, and to be independent of the fourth cone.
* A positive call means "a fourth-cone signal is present", not "functional four-dimensional colour vision".
* The reference list in the poster and docs should be verified before citation (see `docs/04`).
* Novelty has **not** been established: the methods are standard components and related prior work exists (see `docs/08`).

## Licence

MIT (see `LICENSE`); change the copyright holder or licence as appropriate for your institution before publishing.
