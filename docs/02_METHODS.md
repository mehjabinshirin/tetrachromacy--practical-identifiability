# 2. Methods: every model, equation and parameter

File references are to `src/`. Symbols: $\lambda$ wavelength (nm); $\lambda$ grid is 380 to 780 nm in 1 nm steps.

## 2.1 Cone model (`ssmodel.py`)

Source: Stockman & Rider (2023), continuous formulae for the CIE-2006 2-degree cone fundamentals. For each cone class (L, M, S):

1. **Absorbance template.** $\log_{10} A(\theta)$ is a Fourier series with 8 harmonics plus a constant $s$, in the variable $\theta = \pi \log_{10}(\lambda/360)/\log_{10}(850/360)$.
   Peak linear absorbance is 1. Peak wavelengths: L 551.9, M 529.8, S about 417 nm.
2. **Peak shift.** A cone whose peak is moved by $\Delta$ nm is obtained by evaluating the template at $\lambda' = \lambda \cdot \lambda_{\max}/(\lambda_{\max}+\Delta)$ (a shift along log-wavelength).
3. **Absorptance.** $1 - 10^{-\mathrm{OD}\cdot A(\lambda)}$ with peak optical density OD = 0.5 (L), 0.5 (M), 0.4 (S) (2-degree field).
4. **Pre-receptoral filtering.** Divide by $10^{k_{\text{lens}} D_{\text{lens}}(\lambda) + k_{\text{mac}} D_{\text{mac}}(\lambda)}$, where $D_{\text{lens}}$ (9 harmonics, defined up to 660 nm) and $D_{\text{mac}}$ (11 harmonics, 375 to 550 nm)
   are the published Fourier models. $k=1$ is the standard observer.
5. **Energy units.** Multiply by $\lambda$ and normalise to unit peak. The result is the $3\times N_\lambda$ matrix $C$ (rows S, M, L) returned by `cones_for(observer)`.

Verification (`tests/test_model.py`): absorbance peaks, macular density 0.350 at 460 nm, lens density 1.7649 at 400 nm, rho(6 nm) = 0.0346, chance level of the psychometric function.

**The fourth cone** is an M-cone template shifted by $\Delta$ nm toward L (`fourth_cone`, `cone_energy("M", ..., shift=Delta)`), with the same optical density and the observer's own filtering.
This is a modelling choice, not a measured pigment.

## 2.2 Orthogonal ratio rho (`step4_real_model.py`)

$C_3$ = the three standard cone fundamentals as columns (wavelength x 3). $P_3 = C_3 (C_3^T C_3)^{-1} C_3^T$ projects onto their span.
$$\rho = \frac{\lVert (I - P_3)\,c_4 \rVert}{\lVert c_4 \rVert}.$$
It is a ratio of Euclidean norms across wavelength, in energy units. It is **not** a fraction of variance (that would be $\rho^2$) and not a contrast.

## 2.3 Observer population (`ssmodel.sample_observers`)

Each virtual observer has 8 parameters, drawn independently (no correlations are modelled) from the Asano et al. (2016) step-2 standard deviations:

| parameter | symbol | distribution | clipping |
|---|---|---|---|
| lens density scale | $k_{\text{lens}}$ | $1 + N(0, 0.187)$ | $\ge 0.1$ |
| macular pigment scale | $k_{\text{mac}}$ | $1 + N(0, 0.365)$ | $\ge 0$ |
| peak optical density scale L, M, S | $od_L, od_M, od_S$ | $1 + N(0, 0.09), N(0, 0.09), N(0, 0.074)$ | $\ge 0.2$ |
| peak shift L, M, S (nm) | $sh_L, sh_M, sh_S$ | $N(0, 2.0), N(0, 1.5), N(0, 1.3)$ | none |

(Parameter values are in `ssmodel.SD`. Check the 2024 correction to the Asano paper before citing.)

## 2.4 Stimuli (`step6_multimodulation.py`)

* **Primaries:** five Gaussian spectra, FWHM 25 nm, peaks 430, 505, 545, 580, 620 nm ("Set C"), each normalised to unit area. (`PEAKS` environment variable.)
* **Background:** every primary at 0.5 of its maximum drive; a modulation $w$ (5-vector) must keep every drive in [0, 1], i.e. $|w_i| \le 0.5$.
* **Silent planes.** For an assumed anomalous M shift $\Delta_a$, the matrix $A_a = C_a P$ (3x5), with $C_a$ = nominal S, an M cone shifted by $\Delta_a$ (nominal filtering), and nominal L. Its null space (2-D for 5 primaries) is the plane of modulations
  that leave that assumed trichromat unchanged. The main analyses use $\Delta_a \in \{0, 3, 6, 9, 12\}$ nm ("match-range planes", `PLANES`).
* **Directions and amplitudes.** 4 directions per plane at angles 0, 45, 90, 135 degrees (8 if a single plane), each scaled so max $|w_i| = 0.5$, then multiplied by an amplitude fraction:
  0.05, 0.12, 0.30 (multi-plane runs) or 0.04, 0.08, 0.16, 0.32 (single plane). 60 stimuli for 5 planes; 72 for 6 planes; 32 for one plane; 64 for 7 primaries (16 random directions x 4 amplitudes).
* **Maximum deliverable contrast** (`step4_real_model.design`): a linear program (scipy `linprog`) maximising the fourth-cone Weber contrast $a_4\!\cdot\!w / (a_4\!\cdot\!b)$ subject to $A_{3} w = 0$ and $-0.5 \le w_i \le 0.5$.

## 2.5 Observer response model (`step6_multimodulation.py`)

For observer $o$ and stimulus $w$:

* Cone-contrast vector (S, M, L): $\ell = (C_o P w) / (C_o P b)$ elementwise, with $b$ the background (0.5 each).
* Fourth-cone contrast: $f = (c_{4,o} P w)/(c_{4,o} P b)$, where $c_{4,o}$ uses the observer's own filtering and M shift.
* Detectability: $d'^2 = \sum_{k\in\{S,M,L\}} (\ell_k/\sigma_k)^2 + (g_4 f/\sigma_4)^2$, with assumed noise $\sigma_S = 1.5\,\%$, $\sigma_M = \sigma_L = \sigma_4 = 0.5\,\%$ (cone contrast) and $g_4$ the neural gain of the fourth channel
  (1.0 strong, 0.2 low-gain, 0 trichromat).
* Percent correct in a 3-interval oddity task with known signal direction: $P(d') = \int \varphi(x - d')\,\Phi(x)^2\,dx$ (numerical table; $P(0) = 1/3$). Clipped to [1e-6, 1 - 1e-6].
* Trials are Bernoulli draws with that probability.

**Cohorts** (`step7_sequential.py`): *variable* = trichromat from the population; *carrierD* = variable observer plus a fourth cone at shift D nm with $g_4 = 1$;
*lowgain* = shift 3 nm, $g_4 = 0.2$; *pooled* = shift 6 nm, but the fourth cone is averaged into the M channel, M-contrast = 0.5 (M + fourth), and no separate fourth channel (a four-cone, three-channel control).

## 2.6 Calibration model

The test is given $\hat z = z_{\text{true}} + \varepsilon$ with $\varepsilon \sim N(0, F)$ per parameter, in units of the population SD. F = 0.2 means the M peak is known to +-0.3 nm (0.2 x 1.5), L +-0.4 nm, lens +-3.7 %, macular +-7.3 %, OD about +-1.8 %.
`step8_bias.py` additionally (i) adds a constant offset to $\hat z$ for the M peak (the model's prior is not told about it), and (ii) allows separate F for the three opsin peak parameters and the five pre-receptoral/density parameters.

## 2.7 Sequential Bayesian model comparison (`step6.run_observer`, `step7_sequential.py`)

* **M3** (trichromat): parameters $z \sim N(\hat z, F)$; $g_4 = 0$.
* **M4** (carrier): same prior, plus fourth-cone shift $\sim U(2, 14)$ nm and gain $g_4 \sim$ log-uniform(0.05, 1).
* For each model, K = 800 prior samples are drawn per observer; the predicted probability correct for every stimulus is tabulated ($K \times J$ table).
* After each trial the log-likelihood of every sample is updated; the marginal likelihood of each model is the mean likelihood over its samples (importance sampling from the prior).
  $\log_{10}\mathrm{BF} = \log_{10}(\mathrm{ML}_4/\mathrm{ML}_3)$.
* **Decision:** stop at $|\log_{10}\mathrm{BF}| \ge 2$ (BF 100); call "tetrachromat" if positive. Maximum 400 trials; otherwise undecided (treated as not flagged).
* **Adaptive stimulus choice:** posterior model probabilities $\pi_3, \pi_4$ (equal prior odds); for every stimulus $j$ the predicted outcome probability $p_{mj}$ under each model is the posterior-weighted mean over its samples;
  choose $j$ maximising the mutual information between model and outcome, $I_j = H(\pi_3 p_{3j} + \pi_4 p_{4j}) - \pi_3 H(p_{3j}) - \pi_4 H(p_{4j})$, with $H$ the Bernoulli entropy.
* **Fixed schedule (baseline):** a random permutation of all stimuli, repeated in order. This is a weak baseline, not the best possible non-adaptive design.

Known properties: for a correctly specified model, the probability that BF reaches 100 under M3 is at most 1/100 (a Markov / Ville-type bound), which is consistent with the measured 0 of 330. "No fourth cone" cannot be confirmed (BF below 1/100) within 400 trials because M4 nests M3.

## 2.8 Information-gap diagnostic (`diag_identifiability.py`, `calib_test.py`)

For a truth observer with response probabilities $p_j$ and any trichromat with probabilities $q_j(\theta)$, the per-trial information is the Bernoulli KL divergence
$\mathrm{KL}_j = p_j \ln(p_j/q_j) + (1-p_j)\ln((1-p_j)/(1-q_j))$. The diagnostic minimises $\overline{\mathrm{KL}} = \tfrac{1}{J}\sum_j \mathrm{KL}_j$ over the 8 trichromat parameters
(box constraints +-3 SD uncalibrated, or +-f SD around the true values for the calibrated case) using Powell's method with 1 to 2 starts. Implied trials to a Bayes factor of 100 are $\ln(100)/\overline{\mathrm{KL}}$.
The "best single stimulus" column is $\max_j \mathrm{KL}_j$ at the mimic that minimised the *mean*, so it is an optimistic (not achievable) lower bound on trials. Optimiser output is an upper bound on the
true minimum KL, so true separability can only be smaller than reported.

## 2.9 Statistics

Detection rates have exact (Clopper-Pearson) 95 % intervals. "Median trials" is the median over observers who were called, so it understates the cost for those who were not.
Random number generators are seeded (`numpy.random.default_rng(seed)`); seeds are listed in `run_all.sh`.

## 2.10 Compute

Pure Python (numpy, scipy). One sequential-test observer takes about 1.6 s (building two 800 x J tables) plus up to a few seconds of trial updates. The whole sequential analysis is about one hour on a laptop-class CPU.
