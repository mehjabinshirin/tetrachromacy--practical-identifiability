# 5. Presentation guide (poster session, ANAIS 2026)

## 5.1 The one-sentence version

> "People differ so much in the eye's own optics that a stimulus designed to isolate a fourth cone in the average eye usually isn't silent in a real eye, so a trichromat can imitate a carrier;
> in simulation, the test only becomes feasible when you know the observer's own cone peak to about a third of a nanometre and choose stimuli adaptively."

## 5.2 The 2-minute pitch (for passers-by)

1. **Hook (15 s).** "Some women carry the genes for a fourth cone type. Almost none show four-dimensional colour vision in tests. Can we even tell?"
2. **Problem (30 s).** "To test, you need light that stimulates only the fourth cone. But a fourth cone is a few nanometres from the M cone, and people's lenses, macular pigment and cone peaks vary. So light that is 'silent' for the average eye leaks into the other cones of real eyes. In my simulation, 45 % of ordinary people would see a bigger leak than the signal."
3. **Finding (45 s).** "A trichromat with a slightly shifted M cone can imitate a carrier almost perfectly: thousands of trials without extra information. If we calibrate the observer's optics and cone peaks (M peak to about 0.3 nm) and pick each next stimulus by expected information, 88 % of simulated 6-nm carriers are detected in a median of 60 trials with no false alarms among 330 trichromats. A random schedule finds only 13 %."
4. **Caveat (20 s).** "It's a simulation. Calibration to that precision is assumed, not shown, and a bias of 3 nm makes false alarms jump to 38 %."
5. **Close (10 s).** "So the bottleneck is knowing the observer, not the display."

## 5.3 A 5-minute walk through the poster (left to right)

| Poster block | What to say | Key number |
|---|---|---|
| The question | Carriers have the gene, rarely the behaviour (Jordan et al., 2010). Testing needs silent substitution; variability breaks it. | - |
| Simulation design (pipeline) | Five steps: sample eyes, build stimuli, simulate trials, compare two models, decide. Eye model = CIE-2006 (Stockman & Rider); variability from Asano et al. | lens 18.7 %, macular 36.5 %, peaks 1.3 to 2 nm SD |
| Why a standard stimulus fails | Figure 1: the fourth cone (dashed) sits almost on the M cone; only the grey sliver (x10) is new. rho = 0.035. Figure 3: histogram of leaks vs the 2.8 % signal. | rho 0.035; 45 % |
| A trichromat can imitate a carrier | Scatter: if the points hug the diagonal, a trichromat gives the same percent-correct on every stimulus. Left uncalibrated, right calibrated. | 0.0007 vs 0.021 nats |
| Results | Detection vs calibration precision; speed curves; false calls 0/330. | 88 %, 60 trials, 90 %, 25 trials, 13 %, 55 % |
| Takeaways | Four points on the poster. | - |
| Limitations | Pooled controls flagged (24.5 %), bias, no real data. | 38 % at 3 nm bias |

## 5.4 Numbers cheat-sheet (all in `data/`)

| Quantity | Value |
|---|---|
| rho, 3 / 6 / 12 nm | 0.019 / 0.035 / 0.056 |
| Max fourth-cone contrast (Set C, 6 nm / 12 nm) | 2.82 % / 4.45 % |
| Trichromats whose leak exceeds the signal (Set C / Set B) | 45 % / 75 % |
| Signal-to-leak ratio, robust design, 4-10 primaries | 1.0 to 1.3 |
| Information gap, uncalibrated 6 nm carrier | 0.0004 to 0.0010 nats/trial (about 4,500 to 10,700 trials) |
| Calibrated to +-0.3 nm, 6 nm carrier, information gap | 0.0076 nats/trial (about 600 trials uniform; about 41 best-case) |
| Sequential test, 6 nm carrier, +-0.3 nm, adaptive | 88 % [80, 94], median 60 trials (IQR 31 to 116) |
| Same, 12 nm carrier | 90 % [82, 95], median 25 trials |
| Same, random schedule | 13 % (6 nm), 55 % (12 nm) |
| Looser calibration, 6 nm, adaptive | +-0.75 nm: 70 %; +-1.5 nm: 40 % |
| False calls in trichromats | 0/330 at +-0.3 nm (<= 1.1 %); 0/130 each at looser (<= 2.8 %) |
| Pooled four-cone controls flagged | 24.5 % [17, 34] |
| Low-gain carriers detected | 0/70 |
| Bias on M-peak estimate: false calls in trichromats | +-1.5 nm: 1/40; +3 nm: 15/40 |
| Calibration precision split (6 nm, no bias) | opsin good, pre-receptoral poor: 60 %; reverse: 68 %; both good: 88 % |

## 5.5 Anticipated questions and honest answers

**Q1. Is this real data?** No. It is a simulation built on published models of the eye and published population variability. It has not been validated against behavioural data. The claim is about what is *possible in principle under stated assumptions*.

**Q2. Why can't you just use an RGB monitor?** Three primaries span a three-dimensional colour space, so every stimulus a monitor can make is a combination of three independent controls. You need at least four, and here five narrow-band primaries, to keep L, M and S unchanged while moving a fourth cone.

**Q3. What does "silent" mean?** A stimulus change that does not change the signal (catch) of a given set of cones; the method is "silent substitution". Silent for the average observer does not mean silent for you, because your lens and cone peaks differ.

**Q4. Where does the 0.3 nm come from? Can anyone measure that?** It is a simulated calibration error (0.2 population SDs), chosen to map the requirement, not a measured capability. Achieving it in practice is the main open question. Genotyping can fix discrete opsin variants; lens and macular density can be measured by psychophysical methods, but accuracy specific to each has to be established.

**Q5. Why does a carrier look like a trichromat?** Because the fourth cone's peak is within a few nm of the M cone's. In stimuli that leave the standard cones unchanged, its signal looks like the signal of an M cone whose peak is displaced, which ordinary people can have (SD 1.5 nm).

**Q6. Why does adaptive selection make such a difference (88 % vs 13 %)?** It spends trials where the two models predict different outcomes. But the baseline was a random schedule, not an optimised fixed one, so the true gain over a good fixed design is smaller. I haven't measured it.

**Q7. What is a Bayes factor of 100?** The data are 100 times more probable under one model than the other. With equal prior odds that is 99 % posterior probability. A properly specified test then has at most a 1 % chance of falsely calling a trichromat a carrier.

**Q8. Why are there 0 false alarms but you only say "less than 1.1 %"?** With 0 events in 330 trials, the 95 % upper bound on the rate is about 3/330 (exact: 1.1 %). Zero observed does not mean the rate is zero.

**Q9. Do these people really have four-dimensional vision?** The test shows a fourth-cone signal. Whether the brain uses it as a fourth independent channel is a separate question: 24.5 % of simulated controls with four cones but three channels were flagged as well.

**Q10. What about people with 3 nm differences (Ser180Ala-sized)?** Their carriers needed hundreds to thousands of trials even with calibration (3 nm, f = 0.2: about 1,400 uniform; low-gain carriers were never detected).

**Q11. Where does the machine learning come in?** Three places: adaptive stimulus selection (Bayesian experimental design by expected information gain), Bayesian model comparison with Monte Carlo marginal likelihoods, and the identifiability analysis (when can a more flexible latent-variable model be told apart from a restricted one?). The general lesson: nuisance parameters can make a hypothesis untestable until they are constrained.

**Q12. Why the draft paper's numbers (PPV 48 %, 24 trials) are missing?** They did not follow from their own tables (PPV arithmetic) or reproduce when rebuilt, so they are not used.

**Q13. What would convince you the method works?** Real observers: genotyped carriers and controls, a documented calibration protocol with measured accuracy, a multi-primary device, and pre-registered decision rules; plus validation of the simulator against published matching data.

**Q14. Why 400 trials?** An arbitrary practical cap. Detection rises with the cap; the speed curve (figure 5) shows most detected carriers are called within 100 trials.

## 5.6 What not to say

* Do not say "detects tetrachromacy" or "diagnostic test". Say "detects a fourth-cone signal in simulation".
* Do not quote PPV or prevalence figures.
* Do not say a 24-trial test is possible, or that hardware is no obstacle (hardware was not modelled beyond ideal primaries).
* Do not describe the poster figures as measured data.

## 5.7 Demo ideas

* Open `figures/fig6_mimic.png` and ask the audience: "if the dots lie on the diagonal, can you tell the two observers apart?"
* Live: `python src/step4_real_model.py` (5 seconds) shows rho and the leak calculation; `python tests/test_model.py` shows the model matches published values.
* Whiteboard: draw three cone curves, add the fourth just to the right of M, shade the difference.

## Extra questions to expect

**Why 88 % in one place and 82 % in another?** Different random seeds, so different virtual observers. The difference is within sampling error (Fisher p about 0.32; 90 % vs 93 %, p about 0.61).

**Does the test ever say someone is a trichromat?** Not at +-0.3 nm: all 330 simulated trichromats were undecided after 400 trials. It detects carriers; it does not rule them out.

**What has to be calibrated?** All 8 parameters, not only the M peak.
