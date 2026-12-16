# 9. Fact-check of draft poster text (December 2026)

Draft ANAIS poster text and a pasted four-panel outline were checked against the data in this repository. Items below were **corrected or removed** in `poster/ANAIS2026_poster_final.pptx`.

| Draft statement | Problem | What the poster says now |
|---|---|---|
| "96.5% of the 4th cone signal norm is redundant" | 96.5% is 1 - rho, not a share of the vector. For an orthogonal decomposition, 99.94% of the vector's length (99.88% of its energy) lies inside 3-D cone space; 3.46% of its length (0.12% of its energy) lies outside. | "only 3.5% of its norm (0.12% of its energy) lies outside the span of S, M, L" |
| "proving that ..." / "manifold identifiability" | rho is a computed value under a stated cone model; cone space is a linear subspace, not a manifold. | "computed"; "subspace" |
| Observers sampled "across +/-3 SD" | Observers were sampled independently from the Asano et al. (2016) standard deviations. +/-3 SD was only the search bound for the trichromat mimic. | "8 parameters sampled independently (Asano et al., 2016 SDs)" |
| theta = [D_lens, D_macula, lambda_S, lambda_M, lambda_L, lambda_L', g4, sigma_noise], N(mu, Sigma) | Not the parameter set used: the 8 parameters are lens density, macular pigment, peak optical density (L, M, S) and peak shifts (L, M, S); covariance is diagonal; g4 and noise are fixed assumptions. | Parameter list stated in Methods |
| "45% leak exceeds the signal, causing trichromats to match carrier responses" | Two separate results: the leak (45%) and the mimicry information gap. | Stated separately |
| Calibrated information rates 0.0770 and 0.1840 nats/trial | Not in the logs. Calibrated mean information per trial (uniform stimuli) is 0.0076 (6 nm) and 0.0245 (12 nm); best single stimulus 0.112 and 0.287. | "0.0006 -> 0.0076" and "0.0011 -> 0.0245" |
| "Uncalibrated Active 0.0054 nats, ~850 trials" | 0.0054 is the best-single-stimulus bound, not a measured adaptive result. | Removed |
| "expands the information rate by > 14x" | 0.0006 -> 0.0076 is about 13x; 0.0011 -> 0.0245 about 22x. | "more than tenfold" |
| Matrix condition number kappa = 30,943 sets a "rigid physical ceiling" | Value comes from the original draft paper and was not reproduced (4x5 catch matrices here: about 110); condition number did not track deliverable contrast. | Removed |
| M_cone * delta_w = [0 0 0 C4]^T | Sloppy form. | C3 P w = 0 while maximising c4^T P w within drive limits |
| "ultra-short (<30 trial)" testing, "eliminating patient fatigue" | Medians were 60 (6 nm) and 25 (12 nm) trials; fatigue was not studied. | Removed |
| "parvocellular neural gain loss in Alzheimer's and MCI" | g4 in the model is the neural gain of a hypothetical fourth channel in carriers, not a parvocellular measure; no link to dementia was tested. | "Proposed, not tested": optics confound (lens +1 SD: -14% at 440 nm; macular +1 SD: -22%) |
| "camera sensor optimisation" | Speculative; not tested. | Removed from the applications panel |
| "algorithmic rebuttal to viral colour quizzes" | Overclaim. The valid point is linear algebra: three-primary screens cannot isolate a fourth cone. | "online colour quizzes cannot diagnose tetrachromacy" |
| Display gamut "caps" 2.82% contrast | Correct for the maximum contrast five primaries can deliver (drive limits, primary set C, 6 nm, 50% background); gamut does not set the identifiability limit. | "(drive limits)" |

**Wording used earlier in this project that has the same problem:** the draft VSS abstract text produced during this project contained "(rho = 0.035; 96.5% redundant)". If the submission can still be edited, replace it with "3.5% of its norm lies outside L-M-S space".

**ROC panel:** the ROC panel comes from an independent re-run (`src/step9_roc.py`, 100 carriers per condition, 330 trichromats). It gives 82% (6 nm) and 93% (12 nm) detection at Bayes factor 100, whereas the main sequential run gave 88% and 90% (100 carriers each). The two runs agree within sampling error; the poster states both.
