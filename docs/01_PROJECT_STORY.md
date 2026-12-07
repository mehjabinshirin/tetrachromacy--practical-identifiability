# 1. Project story: what was done, in order, and why

This is the honest history of the project, including wrong turns. For a learner it is the most useful document, because it shows
how each result changed the next question. Numbers quoted here come from `data/logs/` unless stated otherwise.

## Phase 0 - Starting point: a draft paper and a grant section

The project began from two documents:

1. A computational paper draft, "Beyond the 3D Gamut: Bounding Fourth-Cone Isolation and Observer Variability in Human Tetrachromacy".
2. A draft "Objectives and Evaluation Criteria" section for an ISCC seed-grant application, which proposed a 5+ primary LED light source (about USD 1,000),
   simulations, and a Go/No-Go gate (build the hardware only if the achievable fourth-cone contrast exceeds twice the detection threshold).

The paper's central claims were: (H1) fourth-cone detectability is governed by the orthogonal ratio rho; (H2) designing stimuli to be robust across an
ensemble of observers raises specificity (reported 55.7 %) and positive predictive value (PPV 48.2 % at a 1 % base rate); (H3) Bayesian adaptive stimulus
selection reaches 95 % confidence in 24 trials.

## Phase 1 - Reading the draft critically

Before any code, the draft was checked for internal consistency. Problems found:

* **PPV arithmetic.** With the table's own sensitivity (75 %), specificity (55.7 %) and a 1 % base rate, PPV from Bayes' rule is about 1.7 %, not 48.2 %.
  (PPV = sens x prev / (sens x prev + (1 - spec) x (1 - prev)).) The naive-design figure (1.6 %) also did not follow (about 0.9 %).
* **"Sensitivity 75 %" is just the 3AFC criterion**, not a measured diagnostic sensitivity.
* **Contrast mismatch.** The best null-space contrast in the primaries table (0.13 %) was below the strong-tetrachromat threshold (0.87 %), so the same stimulus
  could not both be that weak and be detectable.
* **Cohort definitions were circular** (cohorts defined by rho, although rho is determined by the opsin shift).
* The robust-design benefit was asserted, not derived; the 24-trial figure had no measured comparison.
* Hardware plan: a calibrated 5+ primary source for USD 1,000 was optimistic, and access to partner calibration facilities was assumed rather than arranged.

## Phase 2 - Pivot to a computational-only project

Because only partial funding was received, the LED build was dropped. A computational project can still be complete if it states what it can and cannot show.
The Go/No-Go gate was reinterpreted: instead of deciding whether to build hardware, it decides which paper is written (a hardware specification, or a bounded
negative result with minimum requirements).

## Phase 3 - Unverified "completed run" messages

Twice, text appeared in the conversation claiming that Phase 1 steps had been executed, with charts "published to a Studio panel". Nothing had been run in
this environment, no charts existed, and the reported numbers were identical to the draft paper's, to four digits. These were treated as unverified and the
analysis was rebuilt from scratch with code that can be inspected. **Lesson: a result that exactly reproduces the number you started with is a restatement, not a replication.**

## Phase 4 - Step 1: the orthogonal ratio rho (exploratory, superseded)

`src/step1_rho.py` built three cone templates with the Govardovskii et al. (2000) nomogram and a fourth cone shifted from the M cone.

* Small shifts roughly matched the paper (6 nm: 0.0237 vs 0.0228) but the paper's near-linear growth did not reproduce: rho flattens and then falls near 20 nm
  as the fourth cone approaches the L cone and is absorbed into the 3-D span.
* The direction of the shift (from M toward L, or from L toward M) matters a lot (6 nm from L gives 0.034).
* These templates have no lens or macular filtering, so this was a first check only.

## Phase 5 - Step 2: how much fourth-cone contrast can 5 primaries deliver?

`src/step2_nullspace_contrast.py` solved a linear program: maximise the fourth-cone Weber contrast subject to L, M and S being exactly unchanged
(silent substitution), with every primary between 0 and 1 around a 50 % background.

* Result (placeholder templates): a 6 nm carrier could receive 1.4 to 1.9 % contrast, about 10 to 15 times the paper's 0.07 to 0.13 %. The paper's
  contrast definition is not stated, which may explain the gap.
* The condition numbers of the 4x5 catch matrices (about 110) were nowhere near the paper's 30,000 to 65,000, and did not track deliverable contrast.

## Phase 6 - Step 3: virtual observers (placeholder templates)

`src/step3_observers.py` sampled trichromats with analytic placeholder lens and macular templates. A stimulus perfectly silent for the nominal observer left a
residual of several per cent in L, M and S in ordinary trichromats, larger than the fourth-cone signal for most of them. This supported the paper's
false-positive mechanism qualitatively. **These placeholder templates were later replaced; the numbers from this file should not be quoted.**

## Phase 7 - Replace placeholders with the real model

Two published sources were used:

* Stockman & Rider (2023): closed-form formulae for the CIE-2006 2-degree cone absorbance, lens density and macular pigment density. The implementation
  (`src/ssmodel.py`) reproduces their reference values (peaks 551.9 / 529.8 / 417 nm, macular density 0.350 at 460 nm, lens density 1.7649 at 400 nm).
* Asano, Fairchild & Blonde (2016), Table 5: population standard deviations (lens 18.7 %, macular 36.5 %, photopigment density 9.0 / 9.0 / 7.4 %, peak shifts 2.0 / 1.5 / 1.3 nm for L / M / S).
  The paper draft used smaller values (15 % lens, 20 % macular), which understate real variability.

Re-running steps 1 to 3 on this model (`src/step4_real_model.py`) gave:

* rho values 25 to 90 % larger than the draft's (6 nm: 0.0346 vs 0.0228).
* Primary Set C (dense around 530-580 nm) became the best for deliverable contrast (2.82 % at 6 nm), agreeing with the paper's ranking, which the placeholder run had not.
* With 25 nm primaries and a stimulus designed for the nominal observer, 75 % of trichromats leaked more than the signal for Set B (45 % for Set C, the best set).

## Phase 8 - Can robust design or more primaries fix the leak?

Two attempts, both negative:

* **Ensemble-robust design** (limit the worst-case leak over 300 sampled observers): the delivered fourth-cone contrast equalled the allowed leak. The signal-to-leak ratio
  was only about 1.07 to 1.18.
* **More primaries** (`src/step5_primaries_sweep.py`): from 4 to 10 primaries, with optimised peak positions, the ratio rose only from about 1.0 to 1.3, within the noise of a random search.

Interpretation: a fourth cone only a few nm from M behaves almost like a displaced M cone, so anything that excites it also moves M and L.

## Phase 9 - The multi-modulation Bayesian test failed, and why that was informative

The plan was to present several stimulus modulations and compare "trichromat with unknown leak" against "tetrachromat". The first implementation left almost every observer
undecided. Rather than tune parameters, the question was reframed: *how much information per trial separates a carrier from the best-fitting trichromat?*
(`src/diag_identifiability.py`). This is a Kullback-Leibler (KL) divergence between the two models' predicted responses, minimised over the trichromat's parameters.

* Nominal-silent plane, 5 primaries: 0.0004 to 0.0006 nats per trial for a strong 6 nm carrier, i.e. about 8,000 to 10,000 trials to reach a Bayes factor of 100.
* 7 primaries (a 4-D null space): the same, 0.0006 nats (about 8,000 trials). A rank argument (trichromats can only produce rank-3 responses) had predicted a gain; it did not appear.
* Match-range planes (stimuli silent for assumed anomalous M positions from 0 to 12 nm, as in a Rayleigh-match logic): 0.0010 nats (about 4,500 trials), a 1.7x gain.

**Error made and corrected:** I first said that a tenfold change in noise would change trial counts a hundredfold. That is wrong for this model: everything is linear, so
rescaling noise can be offset by rescaling stimulus amplitude, and information per trial at a fixed performance level is unchanged. Noise matters only through the
gamut limit on amplitude. Re-running at lower noise gave the same KL, consistent with this.

## Phase 10 - What does calibration buy?

`src/calib_test.py` repeats the diagnostic but restricts the trichromat mimic to parameters within +-f population SDs of the observer's *true* trichromatic parameters
(f = 3 is roughly uncalibrated, f = 0.2 means the M peak is known to +-0.3 nm). The information gap grows roughly as 1/f until f is about 0.2:
for a 6 nm carrier, from about 7,300 trials to about 600 (uniform stimuli) or 41 (best single stimulus); for a 12 nm carrier, from about 4,300 to 190 or 16.

## Phase 11 - The sequential Bayesian test with calibrated priors (the main result)

`src/step7_sequential.py` runs the actual decision procedure. For each virtual observer: a noisy calibration estimate; two models (calibrated trichromat M3 versus
M3 plus a fourth cone M4); trial-by-trial updating; stop when the Bayes factor reaches 100 either way, or after 400 trials; compare adaptive and random stimulus selection.
After a first pass with 30 observers per cell, the study was tightened to 100 carriers per cell and 330 trichromat controls, with exact confidence intervals. The numbers did not change
materially (e.g. 6 nm carriers at +-0.3 nm: 90 % to 88 %). See `03_RESULTS.md`.

## Phase 12 - Bias and precision sensitivity

Calibration was assumed unbiased. `src/step8_bias.py` added systematic offsets to the M-peak estimate and separated the precision of opsin peaks from that of lens, macular and density parameters.
Carrier detection was insensitive to bias; false calls in trichromats were not: 2.5 % at +-1.5 nm but 38 % at +3 nm. Both calibration groups matter: loosening either to population level cost about 20 to 28 points of detection.

## Phase 13 - Poster

Figures were generated (`src/make_figs_a.py`, `make_fig6.py`, `make_fig7.py`), and the poster was rewritten and compiled (`poster/poster.tex`). Notes on figure honesty:
the mimic figure uses one observer chosen as the typical one among 8 (first pick, which was unusually unfavourable, was discarded for that reason and the selection rule disclosed);
the leak histogram uses Set C (45 %), not Set B (75 %).

## Corrections and caveats that should be disclosed when presenting

1. The draft paper's PPV, specificity and 24-trial claims do not reproduce and are not used.
2. Noise-scale claim (above) was wrong and corrected.
3. Several early numbers came from placeholder templates and are superseded.
4. Three carrier cells in the bias analysis used an unrecorded random seed.
5. Small cells (40 observers) have wide intervals (about +-13 points).
