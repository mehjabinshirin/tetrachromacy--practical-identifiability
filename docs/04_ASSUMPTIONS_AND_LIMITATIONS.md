# 4. Assumptions, limitations, and what would change the conclusions

Use this as a checklist before presenting or writing a paper. For each item: what was assumed, why it matters, and what test would address it.

## 4.1 Modelling assumptions

| # | Assumption | Why it matters | How to test it |
|---|---|---|---|
| 1 | **The fourth cone is an M-cone template shifted by 3 to 15 nm**, with M's optical density and the observer's filtering. | Real carrier pigments (e.g. Ser180Ala-type L variants) are not exactly shifted M templates; the fourth cone's spectral shape drives rho and the mimicry result. | Use measured pigment spectra for known variants; repeat rho and the information gap. |
| 2 | **Ideal observer with a known signal direction and Gaussian noise**, noise levels 0.5 % (L, M, fourth) and 1.5 % (S) cone contrast. | Real observers have lapses, criterion shifts, uncertainty about the signal and non-Gaussian noise; they will do worse. | Add a lapse rate and internal-noise terms; compare with published thresholds. Note: noise *scale* does not change trial counts (linear model) except through the gamut limit. |
| 3 | **Population variability is independent Gaussian** (Asano et al. 2016 SDs), 8 parameters. | Real parameters are correlated (e.g. lens and macular density with age) and non-Gaussian; the SDs were estimated from colour-matching data and have a 2024 correction notice (unchecked here). | Use a correlated sample or a published observer database; read the correction. |
| 4 | **Neural gain of the fourth channel is a single multiplier** (1.0, 0.2, or 0 / pooled). | Real post-receptoral processing is unknown and probably graded. | Treat gain as a continuous nuisance parameter; map detection vs gain. |
| 5 | **Calibration is available, unbiased by default, independent of the fourth cone, and Gaussian** with error F. | The single biggest unknown. No real method was modelled. The achievability of +-0.3 nm on M peak is not shown. | Model specific methods (genotyping, flicker photometry, matching) using measured accuracy; model carrier-specific contamination. |
| 6 | **Linear scaling of detectability with stimulus amplitude** and no adaptation, no spatial/temporal effects, no S-cone/rod intrusion. | Real stimuli have field size, duration, adaptation and rod effects. | Add a nonlinear (Naka-Rushton-type) response and a rod term. |
| 7 | **Primaries are Gaussian with 25 nm FWHM, ideal drive, no quantisation or drift.** | Real devices have spectral tails, 8 to 16 bit drive, thermal drift. | Add device non-idealities (the original plan for Phase 2). |
| 8 | **Prior-sampling inference with K = 800 samples** per model. | Importance sampling from a prior in 8 dimensions is noisy once the data are informative; marginal likelihoods have Monte Carlo error. | Re-run with K = 3,000 and with SMC or nested sampling; compare. |
| 9 | **The "fixed schedule" baseline is a random schedule.** | A designed non-adaptive schedule would do better than 13 %, so "13 % vs 88 %" overstates the value of adaptivity. | Optimise the schedule offline (e.g. by greedy information gain on the prior) and compare. |
| 10 | **The information-gap optimiser is local** (Powell, 1 to 2 starts). | It gives an upper bound on the minimum KL, so true separability could be smaller; some cells have large spread. | Global optimiser (differential evolution), more observers. |

## 4.2 Statistical limitations

* Information-gap results use only 3 observers per row (carrier-size rows) and 8 per cell (calibration curves): shapes are suggestive, not precise. The 3 nm row being better than 6 nm is not physically sensible and indicates noise.
* Bias and precision-split cells have 40 observers (about +-13 points).
* False-call rates were measured at +-0.3 nm calibration (330 trichromats, upper bound 1.1 %) and at looser calibration (130 each, upper bound 2.8 %). Rates in the 0.5 to 1 % range cannot be resolved.
* Bias was tested only on the M peak, one direction at a time, with values 0.3, 0.75, 1.5 and 3 nm (carriers) and +-1.5, +3 nm (trichromats). The tolerance threshold between 1.5 and 3 nm is not mapped.
* Seeds for three carrier cells in the bias analysis (+0.3, -0.3, +0.75 nm) were not recorded; outcomes are saved in `data/results_step8.json` but cannot be regenerated exactly.

## 4.3 Interpretation limits

* **A positive call is not proof of 4D colour vision.** 24.5 % of "pooled" controls (four cones merged into three channels) were flagged. Establishing functional tetrachromacy needs evidence that the fourth channel is post-receptorally independent.
* **Low-gain carriers are undetectable** at this calibration precision (0 of 70).
* **No prevalence or PPV claim is made.** PPV also needs the base rate of functional carriers (unknown) and the misclassification rate of pooled-type observers. Illustrative lower bounds (sensitivity 80 %, false-alarm rate 1.1 %) would be about 42 % at a 1 % base rate, but they are conditional on all assumptions above.
* **Calibration circularity:** the observers' calibration was given, not measured. For real carriers, a colour match used to calibrate the M peak is itself affected by the fourth cone.
* **Simulation only.** No human data; the model has not been validated against published behavioural results (e.g. Jordan et al. 2010 matching behaviour).

## 4.4 Things in the original draft paper that this work does NOT support

* Specificity of 55.7 % and PPV of 48.2 % (do not follow from the stated sensitivity and specificity).
* A rapid 24-trial protocol with no calibration.
* A condition-number target kappa < 35,000 as a design criterion (condition numbers of the 4x5 catch matrices here are about 110 and did not track deliverable contrast).
* rho values of 0.0035 / 0.0109 / 0.0228 / 0.0447.
* The "100 million colours" figure for a tetrachromat is widely repeated but not derived here; do not cite it without a source.

## 4.5 References: verify before citing

Stockman A, Rider AT (2023) *Color Research & Application* 48 (formulae for standard and individual human cone spectral sensitivities) - volume and pages not confirmed here.
Asano Y, Fairchild MD, Blonde L (2016) Individual colorimetric observer model. *PLoS ONE* 11(2):e0145671 - check the 2024 correction.
Jordan G, Deeb SS, Bosten JM, Mollon JD (2010) The dimensionality of color vision in carriers of anomalous trichromacy. *Journal of Vision* 10(8):12 - details recalled, not rechecked.
Govardovskii VI et al. (2000) In search of the visual pigment template. *Visual Neuroscience* 17:509-528 - used only in superseded exploratory scripts.
