# 6. Learning guide: the concepts behind this project, from first principles

Work through the sections in order; each ends with a small exercise you can run with the code in this repository. Section numbers in brackets point to `02_METHODS.md`.

---
## 6.1 How the eye turns light into three numbers

Light arriving at the eye is a spectrum $s(\lambda)$: power at each wavelength. Each cone class has a sensitivity curve $c_k(\lambda)$ (k = L, M, S). A cone's response is the weighted sum of the light it absorbs,
$$r_k = \sum_\lambda c_k(\lambda)\, s(\lambda) = c_k \cdot s,$$
a dot product between the spectrum and the sensitivity vector. Different spectra can give the same three numbers $(r_L, r_M, r_S)$; such spectra look identical and are called **metamers**. All colour matching, colour displays and colour science rest on this fact.

*Exercise 1.* In `src/ssmodel.py`, `cones_for()` returns a 3 x N matrix $C$ of cone sensitivities. Pick any spectrum `s` (length 401) and compute `C @ s`. Add to `s` any vector `v` with `C @ v = 0` and check that the response does not change. (Hint: `scipy.linalg.null_space(C)`.)

## 6.2 Spectra as vectors: projection and null space

The spectrum lives in a space with one axis per wavelength (401 dimensions here). The three cones pick out a **3-D subspace** (the span of $c_L, c_M, c_S$). Any spectrum splits into a part inside this subspace and a part orthogonal to it. The orthogonal part is invisible to a trichromat, because it changes no cone's response: it is the **metameric black** or **null space**.

A fourth cone $c_4$ would respond to light. Decompose it:
$$c_4 = P_3 c_4 + (I - P_3) c_4, \qquad P_3 = C_3 (C_3^T C_3)^{-1} C_3^T.$$
The first term is already captured by L, M, S; only the second term is **new information**. The ratio $\rho = \lVert (I-P_3)c_4 \rVert / \lVert c_4 \rVert$ measures how much of the fourth cone is new. For a 6 nm shift from M, $\rho = 0.035$: 96.5 % of its length is redundant.

*Exercise 2.* Compute $\rho$ for shifts of 0.5 to 20 nm with `fourth_cone(shift)` (see `src/step4_real_model.py`) and plot it. Why does it flatten at large shifts? (Think about what the fourth cone looks like once it is close to the L cone.)

## 6.3 Silent substitution and multi-primary stimuli

To test a fourth cone, you need two lights that give the *same* L, M, S responses but different fourth-cone responses. With $n$ primary lights of adjustable intensity $w \in \mathbb{R}^n$, the cone responses are $A w$ with $A = C P$ (3 x n).
Requiring $A w = 0$ leaves an $(n-3)$-dimensional space of "silent" modulations. With 3 primaries (an RGB monitor) there is nothing left, so a monitor cannot isolate a fourth cone; with 5 primaries there is a 2-D plane.
Within that plane you want the modulation giving the **largest fourth-cone response**, subject to physical limits (each primary between 0 and 100 %): this is a **linear program** (`scipy.optimize.linprog`; `design()` in `step4_real_model.py`).

*Exercise 3.* Run the design for 3, 4, 5 and 6 primaries. Which counts give a nonzero fourth-cone contrast? What happens to the best contrast as you add primaries? (Spoiler from `step5`: it barely changes.)

## 6.4 Why "silent" is only silent for one eye

Real eyes differ: the lens yellows with age, macular pigment varies between individuals, and cone peak wavelengths differ by a few nm. These change the matrix $C$ for each person. A stimulus that is exactly silent for the standard observer has
$A_{\text{person}}\, w \neq 0$: the **leak**. The leak is the same kind of signal as the thing you are trying to detect (a small, unexpected cone response), so an ordinary person can look like a carrier. In the simulations, 45 % (best primaries) to 75 % of ordinary trichromats leak more than the carrier's signal.

*Exercise 4.* Use `sample_observers(1000, rng)` and `cones_for(o)` to reproduce `figures/fig3_leak_vs_signal.png`. Which of the 8 parameters contributes most to the leak? (Try setting each SD to zero in turn.)

## 6.5 Detecting small signals: d-prime and the 3AFC task

In a three-interval oddity task two intervals are identical and one differs. If the difference produces an internal signal of $d'$ standard deviations (Gaussian noise), the probability of picking the odd interval is
$$P(\text{correct}) = \int \varphi(x - d')\,\Phi(x)^2\, dx,$$
which equals 1/3 at $d' = 0$ and approaches 1 as $d'$ grows. Here $d'$ combines the cone contrasts as $d'^2 = \sum_k (\ell_k/\sigma_k)^2 + (g_4 f/\sigma_4)^2$: leaks $\ell_k$ and the fourth-cone signal $f$ each add in quadrature.
Because everything is linear in the stimulus amplitude, doubling the noise is the same as halving the amplitude.

*Exercise 5.* Plot `pcorr(d)` for $d' \in [0, 5]$ (`step6_multimodulation.py`). At what $d'$ is performance 75 %? What fraction of trials would you lose to chance with $d' = 1$?

## 6.6 Bayesian model comparison

Two hypotheses about an observer: **M3** (three cone classes with unknown physiological parameters) and **M4** (the same plus a fourth cone with unknown shift and gain). Each predicts a probability of a correct answer for every stimulus. After data $D$,
$$\mathrm{BF} = \frac{p(D \mid M_4)}{p(D \mid M_3)}, \qquad p(D \mid M) = \int p(D \mid \theta, M)\, p(\theta \mid M)\, d\theta.$$
The marginal likelihood averages over the unknown parameters with the prior, so a more flexible model is **automatically penalised** (an Occam factor) unless the data demand the extra flexibility. A Bayes factor of 100 means the data are 100 times more probable under M4; with equal prior odds the posterior probability of M4 is 99 %.

*Sequential testing.* You may stop whenever the BF crosses a threshold. For a correctly specified null model, the probability that the BF ever exceeds 100 is at most 1/100 (Ville's inequality for likelihood-ratio martingales). This is why the observed 0 of 330 false calls is expected, and why the guarantee **fails** when the model is wrong (bias of 3 nm gave 38 % false calls; pooled controls were flagged 24.5 % of the time).

*Nested models and "no evidence for the null".* M3 is a special case of M4 ($g_4 \to 0$), so M4 can always fit nearly as well; strong evidence *for* M3 is slow to accumulate. Almost no trichromats were confirmed as trichromats in 400 trials.

*Exercise 6.* In `step6_multimodulation.run_observer`, change the threshold `thr` from 2 to 1 and 3. How do detection rate, false-call rate and trial count trade off? (Use `step7_sequential.py` with `variable` and `carrier6`.)

## 6.7 Computing the marginal likelihood by sampling

The integral over parameters is computed by drawing K samples from the prior and averaging the likelihood of the data. This is simple but wasteful: when the data are informative, almost all prior samples have negligible likelihood and a few dominate. With K = 800 samples in 8 dimensions the estimate is noisy; this is
why calibrated (narrow) priors were essential for the test to work, and why the first attempt with the full population prior left nearly everyone undecided. Better methods: sequential Monte Carlo, nested sampling, Laplace approximations.

*Exercise 7.* Estimate the Monte Carlo error of $\log_{10}\mathrm{BF}$ for one observer by repeating `run_observer` with different seeds. Does K = 3,000 help?

## 6.8 Information theory: how many trials do you need?

The **Kullback-Leibler divergence** between the true outcome probability $p$ and a model's $q$ for a binary outcome is
$$\mathrm{KL}(p \,\|\, q) = p \ln\frac{p}{q} + (1-p)\ln\frac{1-p}{1-q}.$$
It is the average log-likelihood ratio per trial in favour of the truth. By Wald's argument, the expected number of trials to accumulate a log-likelihood ratio of $\ln 100 \approx 4.6$ is about $4.6/\mathrm{KL}$.

This yields a **model-free bound on testability**. Take the observer's true response probabilities (a carrier) and find the trichromat that mimics them best, i.e. minimises KL. If even the best mimic has tiny KL (here 0.0004 to 0.0023 nats per trial), then thousands of trials are needed *however* the test is analysed.
This is an **identifiability** result: the two hypotheses are nearly indistinguishable given the nuisance parameters. Constraining the nuisance parameters (calibration) shrinks the set of mimics and raises the minimum KL (0.0076 nats/trial at +-0.3 nm for a 6 nm carrier; 0.0245 for 12 nm).

*Adaptive design.* The next stimulus is chosen to maximise the **expected information gain**: the mutual information between the (unknown) model label and the next outcome,
$I_j = H(\pi_3 p_{3j} + \pi_4 p_{4j}) - \pi_3 H(p_{3j}) - \pi_4 H(p_{4j})$. Stimuli where the two models predict different probabilities score high; stimuli both models predict equally score zero.

*Exercise 8.* Using `data/logs/calib_carrier6.txt`, plot trials-to-BF100 against calibration $f$ on log-log axes. What slope do you get (roughly $1/f$)? Why does it level off below $f \approx 0.2$?

## 6.9 Nuisance parameters, calibration, bias and misspecification

**Nuisance parameters** are quantities you don't care about but that affect the data (here: lens, macular pigment, cone peaks). They create *rival explanations*. Two ways to handle them: marginalise over a broad prior (expensive in power) or measure them (calibration).
Calibration does not need to be perfect, but its errors matter in two ways: *random* error (modelled with $F$) costs power; *systematic* error (bias) makes the model misspecified, and a flexible alternative (M4) will explain the discrepancy, producing false positives. This is the general reason Bayesian model comparison with a mis-specified null is dangerous.

*Exercise 9.* Using `step8_bias.py`, run `variable` observers with bias +2.0 and +2.5 nm (40 observers each, about 70 s per run) to locate where false calls start to rise.

## 6.10 Simulation hygiene (lessons from this project)

1. **A result that exactly reproduces the number you started with is a restatement, not a replication.** Rebuild with code you can read.
2. **Replace placeholders early.** The first leak figures (placeholder lens templates) overstated the S-cone leak; the real model changed the best primary set and the rho values.
3. **Check the arithmetic in published tables.** PPV, specificity and sensitivity are linked by Bayes' rule.
4. **Zero events is not zero rate.** Report an exact upper bound (rule of three, or Clopper-Pearson).
5. **Do not cherry-pick the illustration.** The mimic figure uses a typical observer chosen by a stated rule after the first pick was atypical.
6. **Beware linear-scaling slips.** I wrongly claimed that noise changes trial counts quadratically; in a linear model stimulus amplitude can compensate.
7. **Seed everything and record seeds.** Three cells here lost theirs.
8. **State what the assumed quantities are.** Noise levels, calibration error and gain are assumptions, not measurements.

## 6.11 Glossary

* **Anomalous trichromacy:** colour vision with three cone classes of which one (L or M) has a shifted peak.
* **Carrier (here):** a heterozygous woman with both a normal and an anomalous L/M opsin gene; may have four cone classes.
* **Metamer:** physically different lights that look identical.
* **Metameric black / null space:** spectra that produce zero response in all three cone types.
* **Silent substitution:** changing a stimulus so that selected cone classes see no change.
* **Weber contrast:** change in cone excitation divided by background excitation.
* **Opsin:** the cone photopigment protein; its sequence sets the peak wavelength.
* **Macular pigment / lens density:** yellowish filters in front of the photoreceptors.
* **3AFC oddity:** three-interval task in which the observer picks the one that differs.
* **d-prime ($d'$):** signal strength in noise standard deviations.
* **Bayes factor (BF):** ratio of how well two models predicted the data.
* **Marginal likelihood:** likelihood averaged over a model's parameter prior.
* **KL divergence:** expected log-likelihood ratio per observation between two distributions.
* **Identifiability:** whether different hypotheses can in principle be told apart from the data.
* **Importance sampling (from the prior):** estimating an integral by averaging over samples from the prior.
* **Clopper-Pearson interval:** exact binomial confidence interval.

## 6.12 Reading list (verify details before citing)

* Stockman A, Rider AT (2023). Formulae for generating standard and individual human cone spectral sensitivities. *Color Research & Application*. (The model implemented here.)
* Asano Y, Fairchild MD, Blonde L (2016). Individual colorimetric observer model. *PLoS ONE* 11(2):e0145671. (Population variability.)
* Jordan G, Deeb SS, Bosten JM, Mollon JD (2010). The dimensionality of color vision in carriers of anomalous trichromacy. *Journal of Vision* 10(8):12.
* Estevez O, Spekreijse H (1982). The "silent substitution" method in visual research. *Vision Research* 22:681-691.
* Kass RE, Raftery AE (1995). Bayes factors. *Journal of the American Statistical Association* 90:773-795.
* Lindley DV (1956). On a measure of the information provided by an experiment. *Annals of Mathematical Statistics* 27:986-1005. (Expected information gain; the basis of Bayesian experimental design.)
* Cover TM, Thomas JA. *Elements of Information Theory.* (KL divergence.)
* Wickens TD. *Elementary Signal Detection Theory.* (d-prime and forced-choice tasks.)
