# 8. Related work and what can (and cannot) be claimed as new

**Status: preliminary, written from a limited web search (a handful of queries, December 2026). It is NOT a systematic literature review. Do not state that this work is "the first" or "novel" until a systematic search has been done
(Google Scholar, Web of Science/Scopus, PubMed, bioRxiv, arXiv, PsyArXiv; forward citations of the papers below) and the advisor and the Cambridge colour-vision group literature have been consulted.**
All references below should be checked against the originals before citing.

## 8.1 Established prior work (not new)

| Topic | Prior work found | Relevance to this project |
|---|---|---|
| Carriers of anomalous trichromacy may be tetrachromatic; behavioural tests | Jordan & Mollon (1993) *Vision Research* 33(11):1495-1508 (ratio-matching test); Jordan, Deeb, Bosten & Mollon (2010) *Journal of Vision* 10(8):12 (1 of 24 obligate deuteranomalous carriers behaved tetrachromatically on all tests; Rayleigh-region discrimination and a multidimensional-scaling test using stimuli near-metameric for normals but distinct for deuteranomals, after Bosten, Robinson, Jordan & Mollon 2005); review: Jordan & Mollon (2019) "Tetrachromacy: the mysterious case of extra-ordinary color vision" | The experimental problem, and the point that the genotype or retina alone does not give dimensionality. The "pooled four-cone control" idea corresponds to the "weak vs strong tetrachromacy" distinction in this literature. |
| Modelling of fourth-cone information | Wachtler, Doi, Lee & Sejnowski (2007), cited in Jordan et al. (2010): natural scenes may carry too little information for unsupervised learning of a fourth-cone signal. Jordan et al. (2010) also contain modelling of how well a deuteranomalous signal would separate their test stimuli for individual carriers. | Related modelling of carrier detectability; I did not find a study that sets out the information-gap / identifiability analysis used here, but my search was limited. |
| Silent substitution and tetrachromacy of the periphery | Bongard & Smirnov (1956) replacement colorimetry; Danilova & Mollon (2022) *Vision Research* 195:107952 | The method of using more than three primaries to test dimensionality dates back decades. |
| Monte Carlo simulation of observer variability on silent-substitution leak, with the same 8 Asano parameters | Spitschan et al. (2017) PNAS (melanopsin-directed stimulation; supplement "Simulation of biological variability causing inadvertent cone contrast": 1,000 recalculations varying lens, macular pigment, L/M/S cone density and peak) ; Spitschan & Woelders (2018) *Frontiers in Neurology* 9:941 | **The leak simulation in this project (45 to 75 % of observers) applies an established approach to a new target (a fourth cone close to M).** |
| Individual observer calibration for silent substitution | Uprety et al. (2021); Carter, Uprety, Adhikari, Feigl, Zele (2023) STAR Protocols, DOI 10.1016/j.xpro.2023.102126 | The conclusion "calibrate the individual observer" is standard advice in silent-substitution work. |
| Bayesian adaptive stimulus selection, expected information gain, model discrimination | Kontsevich & Tyler (1999) *Vision Research*; Cavagnaro, Myung, Pitt & Kujala (2010) adaptive design optimisation for model discrimination (*Neural Computation*); Bak & Pillow (2018) *Journal of Vision* (adaptive selection for psychometric functions); bioRxiv "Bayesian adaptive stimulus selection for dissociating models of psychophysical data" | The adaptive design used here (mutual information between model label and outcome) is a standard technique; applying it is not new. |
| Adaptive estimation of an individual's cone fundamentals from simulated 3AFC oddity judgments | Casco-Rodriguez, Hong, Brainard, Feather & Lipshutz (2026, bioRxiv): "Model-optimized stimulus distortions for adaptive estimation of individual sensory representations" (individual colorimetric observer model; about 500 trials) | **Very close to the calibration problem assumed here.** It suggests a route to realise the calibration, and shows that the calibration cost is substantial (about 500 trials, about an hour) and is not counted in this project's trial numbers. |
| Orthogonal decomposition of a spectrum into a component in the cone span and a "metameric black" | Textbook colorimetry (e.g. Wyszecki & Stiles; Cohen's fundamental/black decomposition) | The projection and rho are standard linear algebra applied to a hypothetical fourth cone. |
| Multi-primary stimuli and 3 primaries can't test a fourth cone | Basic dimensionality argument; explained in public sources and the Jordan & Mollon literature | Not new. |

## 8.2 What might be new (hypotheses, not claims)

These are the parts I did not find in my limited search, and which could be a contribution if a systematic search confirms it:

1. A quantitative **identifiability bound** for carrier-versus-trichromat discrimination under population variability: the minimum KL information (per trial) between a fourth-cone observer and its best-fitting physiological trichromat, and the resulting trial counts, as a function of carrier shift and calibration precision.
2. The **calibration-precision requirement** (e.g. M peak known to about +-0.3 nm, plus lens/macular parameters) and the **sensitivity to calibration bias** (false calls 38 % at a 3 nm bias).
3. Simulated **sequential Bayesian detection** of a fourth cone with calibrated priors, including the finding that adaptive selection greatly outperforms a random schedule (with the caveats in `04`).

Even for these, parts of the approach exist elsewhere (items above), and related modelling may exist in the carrier literature (e.g. in Jordan et al. 2010 or later work) that I did not read in full.

## 8.3 What should not be claimed

* That the project is "the first" computational study of tetrachromacy detection, or that the methods are new. Methods are standard components (silent substitution, Monte Carlo observer variability, Bayesian adaptive design, KL-based identifiability); the contribution, if any, is their combination for this question.
* That the results apply to real observers: they are simulations with assumed noise and calibration.

## 8.4 Corrections to statements made earlier in this project

* The draft paper's statement "1 of 24 obligate deuteranomaly carriers" **matches** the abstract of Jordan et al. (2010). An earlier concern about this number was unfounded. A "1 of 14" figure in the 2019 review refers to the earlier (1993) ratio-matching study.
* The draft paper's attribution of conclusions to "Newcastle University and Cleveland Clinic" has no citation and was not checked.

## 8.5 Suggested systematic search (an afternoon)

1. Google Scholar / Scopus: ("tetrachromacy" OR "fourth cone") AND ("silent substitution" OR "metamer") AND ("simulation" OR "observer variability").
2. Forward-citations of Jordan et al. (2010), Jordan & Mollon (2019), Spitschan et al. (2017), Uprety et al. (2021), Casco-Rodriguez et al. (2026).
3. bioRxiv/arXiv/PsyArXiv: "tetrachromacy" "identifiability"; "individual colorimetric observer" "carrier".
4. Ask the advisor and, if appropriate, the Cambridge (Mollon, Jordan, Bosten) and Brainard-lab groups whether this has been analysed.
