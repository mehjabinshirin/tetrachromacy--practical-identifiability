// ANAIS 2026 poster, version 3: ordered Introduction > Aim > Methodology > Results > Applications > Discussion > Conclusions > Limitations.
// Usage: node build_poster_v3.js ["Poster title"] [output-name]
const pptxgen = require("pptxgenjs");
const fs = require("fs"), path = require("path");
const FIG = path.join(__dirname, "..", "figures"), LOGO = path.join(__dirname, "logos");
const TITLE = process.argv[2] || "A Computational Observer Framework for Structural Identifiability and Bayesian Active Learning in Human Tetrachromacy";
const OUT = process.argv[3] || "ANAIS2026_poster_v3";
const BAR = "BE7500", BORDER = "E08A00", CREAM = "FFE699", TINT = "FFF3DC", NAVY = "1F3A5F", INK = "1F2937", MUTED = "5B6472", AMBER_DK = "A05A00", WHITE = "FFFFFF", GREY = "7A8190";
const FONT = "Arial", W = 33.11, H = 46.81, M = 1.0, GAP = 0.7, CW = (W - 2 * M - 2 * GAP) / 3;
const X = [M, M + CW + GAP, M + 2 * (CW + GAP)], PAD = 0.45, IN_W = CW - 2 * PAD;
const BODY = 26, BAR_H = 0.95, GAPC = 0.42;
function pngSize(f) { const b = fs.readFileSync(f); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; }
const pres = new pptxgen();
pres.defineLayout({ name: "A0_PORTRAIT", width: W, height: H }); pres.layout = "A0_PORTRAIT";
pres.title = TITLE; pres.author = "Mehjabin Shirin; Shiva Ram Male"; pres.subject = "ANAIS 2026 poster";
const s = pres.addSlide(); s.background = { color: WHITE };

let OPS = []; const push = fn => OPS.push(fn);
function estH(text, pt, w) { const cpl = Math.max(8, Math.floor(w / (pt * 0.495 / 72))); const lines = text.split("\n").reduce((a, p) => a + Math.max(1, Math.ceil(p.length / cpl)), 0); return lines * pt * 1.22 / 72; }
function card(col, y, title, build) {
  OPS = []; const c = { x: X[col] + PAD, y: y + BAR_H + 0.3, w: IN_W };
  const end = build(c, c.y); const h = end - y + 0.12; const ops = OPS;
  s.addShape(pres.shapes.RECTANGLE, { x: X[col], y, w: CW, h, fill: { color: WHITE }, line: { color: BORDER, width: 1.25 } });
  s.addShape(pres.shapes.RECTANGLE, { x: X[col], y, w: CW, h: BAR_H, fill: { color: BAR }, line: { color: BORDER, width: 1 } });
  s.addText(title, { x: X[col] + 0.4, y, w: CW - 0.8, h: BAR_H, fontFace: FONT, fontSize: 32, bold: true, color: WHITE, margin: 0, valign: "middle", isTextBox: true });
  ops.forEach(f => f()); console.log(title.padEnd(30), "y", y.toFixed(1), "-> bottom", (y + h).toFixed(1));
  return y + h + GAPC;
}
function para(c, y, text, opt = {}) {
  const pt = opt.pt || BODY, h = estH(typeof text === "string" ? text : text.map(r => r.text).join(""), pt, c.w) + 0.08;
  push(() => s.addText(text, Object.assign({ x: c.x, y, w: c.w, h, fontFace: FONT, fontSize: pt, color: INK, margin: 0, valign: "top", isTextBox: true }, opt.o || {})));
  return y + h + (opt.gap === undefined ? 0.2 : opt.gap);
}
function sub(c, y, text) { push(() => { s.addShape(pres.shapes.RECTANGLE, { x: c.x - 0.15, y, w: c.w + 0.3, h: 0.72, fill: { color: TINT }, line: { color: TINT, width: 0 } });
  s.addText(text, { x: c.x, y, w: c.w, h: 0.72, fontFace: FONT, fontSize: 27, bold: true, color: AMBER_DK, margin: 0, valign: "middle", isTextBox: true }); }); return y + 0.72 + 0.22; }
function img(c, y, file, alt, wFrac = 1, dir = FIG) { const f = path.join(dir, file), z = pngSize(f), w = c.w * wFrac, h = w * z.h / z.w; push(() => s.addImage({ path: f, x: c.x + (c.w - w) / 2, y, w, h, altText: alt })); return y + h + 0.1; }
function cap(c, y, text) { return para(c, y, text, { pt: 19, o: { color: MUTED, italic: true }, gap: 0.3 }); }
function runs(parts, base = {}) { return parts.map(p => ({ text: p[0], options: Object.assign({}, base, p[1] || {}) })); }
const LB = t => [t, { bold: true, color: AMBER_DK }];

// ---------------- header (your design: cream frame, logos, one title) ----------------
const HY = 1.0, HH = 4.4;
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: HY, w: W - 2 * M, h: HH, fill: { color: CREAM }, line: { color: BAR, width: 6 }, rectRadius: 0.13 });
s.addImage({ path: path.join(LOGO, "Logo_UoH.png"), x: 1.4, y: 1.8, w: 2.9, h: 2.9, altText: "University of Hyderabad logo" });
s.addImage({ path: path.join(LOGO, "Logo_IoE.png"), x: 4.6, y: 1.8, w: 2.1, h: 2.9, altText: "Institution of Eminence logo" });
s.addShape(pres.shapes.LINE, { x: 7.0, y: 1.6, w: 0, h: 3.3, line: { color: BAR, width: 2 } }); s.addShape(pres.shapes.LINE, { x: 25.9, y: 1.6, w: 0, h: 3.3, line: { color: BAR, width: 2 } });
s.addText(TITLE, { x: 7.5, y: 1.3, w: 18.0, h: 2.35, fontFace: FONT, fontSize: 36, bold: true, color: NAVY, align: "center", valign: "middle", margin: 0, isTextBox: true });
s.addText(runs([["Mehjabin Shirin\u00B9   Shiva Ram Male\u00B9", { bold: true, fontSize: 29, breakLine: true }], ["\u00B9School of Medical Sciences, University of Hyderabad, India    |    Annual Nepal AI School (ANAIS 2026)", { fontSize: 21 }]]), { x: 7.5, y: 3.65, w: 18.0, h: 1.2, fontFace: FONT, color: NAVY, align: "center", valign: "top", margin: 0, isTextBox: true });
[["Logo_ANAIS.png", 1.2, 27.4, 1.4, 3.4, 0.9, "ANAIS logo"], ["Logo_NAAMII.png", 2.6, 27.2, 2.7, 3.8, 0.9, "NAAMII logo"], ["Logo_ISCC.png", 4.0, 27.9, 4.1, 2.2, 0.9, "Inter-Society Color Council logo"]].forEach(([f, ty, lx, ly, lw, lh, alt]) => {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 26.4, y: ty, w: 5.3, h: 1.2, fill: { color: WHITE }, line: { color: BORDER, width: 1.25 }, rectRadius: 0.1 });
  s.addImage({ path: path.join(LOGO, f), x: lx, y: ly, w: lw, h: lh, altText: alt }); });

const Y0 = HY + HH + 0.55;
let y1 = Y0, y2 = Y0, y3 = Y0;

// ================= COLUMN 1: 1 Introduction, 2 Aim, 3 Methodology =================
y1 = card(0, y1, "1  Introduction", (c, y) => {
  y = para(c, y, "Heterozygous carriers of anomalous trichromacy can express a fourth cone photopigment through random X-chromosome inactivation, yet functional four-dimensional colour vision is rare (Jordan et al., 2010).");
  y = para(c, y, "Detecting it needs light that drives the fourth cone while L, M and S see no change (silent substitution), which takes more than three primaries. But lens density, macular pigment and cone peaks vary between people, so light silent for the average eye is not silent for real eyes, and a fourth cone close to M is easily confused with that leak.", { gap: 0.25 });
  y = img(c, y, "fig9_cone_mosaic_schematic.png", "Schematic cone mosaics: a trichromat with S, M and L cones, and a carrier with an additional fourth cone class", 0.92);
  return cap(c, y, "Fig. 1. Cone mosaics of a trichromat and a carrier. Original illustration by the authors (Python/matplotlib); proportions are illustrative, not data.");
});
y1 = card(0, y1, "2  Aim", (c, y) => para(c, y, "To quantify, in simulation, how well a fourth-cone signal can be separated from natural variation in the eye's optics, and what observer calibration and test design are needed for reliable detection.", { pt: 27 }));
y1 = card(0, y1, "3  Methodology", (c, y) => {
  const steps = [["1  Sample virtual observers", "lens, macular pigment, cone peaks (Asano et al., 2016)"], ["2  Build stimuli", "5 narrow-band primaries; planes silent for assumed M shifts"], ["3  Simulate trials", "3-interval oddity task; ideal observer, assumed noise"], ["4  Compare two models", "calibrated trichromat vs the same plus a fourth cone"], ["5  Choose next stimulus, decide", "expected information gain; stop at BF 100 or 400 trials"]];
  steps.forEach((st, i) => { const yy = y;
    push(() => { s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: c.x, y: yy, w: c.w, h: 1.1, fill: { color: i === 3 ? "FFE2AE" : TINT }, line: { color: BORDER, width: 1.25 }, rectRadius: 0.12 });
      s.addText([{ text: st[0], options: { bold: true, fontSize: 26, color: NAVY, breakLine: true } }, { text: st[1], options: { fontSize: 20, color: INK } }], { x: c.x + 0.25, y: yy + 0.04, w: c.w - 0.5, h: 1.0, fontFace: FONT, margin: 0, valign: "middle", isTextBox: true }); });
    y += 1.1; if (i < 4) { const ay = y; push(() => s.addShape(pres.shapes.DOWN_ARROW, { x: c.x + c.w / 2 - 0.22, y: ay + 0.03, w: 0.44, h: 0.25, fill: { color: MUTED }, line: { color: MUTED, width: 0 } })); y += 0.31; } });
  y = cap(c, y + 0.08, "Fig. 2. Simulation and inference pipeline (original diagram).");
  const sb = (t) => ({ text: t, options: { subscript: true } });
  const bl = (parts, gap = 0.1) => { y = para(c, y, parts.map(p => (typeof p === "string" ? { text: p, options: {} } : p)), { pt: 22, gap }); };
  const hd = (t) => ({ text: t, options: { bold: true, color: AMBER_DK } });
  bl([hd("Eye model. "), "CIE-2006 cones, lens, macular densities (Stockman & Rider, 2023); R", sb("i"), " = \u222B I(\u03BB) T", sb("i"), "(\u03BB) O(\u03BB) d\u03BB, with O the lens \u00D7 macular transmittance."]);
  bl([hd("Observers. "), "8 parameters sampled independently (Asano et al., 2016 SDs): lens 18.7%, macular pigment 36.5%, optical density 7\u20139%, cone peaks 1.3\u20132.0 nm."]);
  bl([hd("Stimuli. "), "Gaussian primaries at 430, 505, 545, 580, 620 nm (FWHM 25 nm). Silent substitution: C", sb("3"), "P w = 0 while maximising c", sb("4"), "\u1D40P w within drive limits (linear programme). Fourth cone: M template shifted 3\u201315 nm; \u03C1 = \u2016(I \u2212 P", sb("3"), ")c", sb("4"), "\u2016 / \u2016c", sb("4"), "\u2016."]);
  bl([hd("Response. "), "d\u2032\u00B2 = \u03A3 (\u2113", sb("k"), "/\u03C3", sb("k"), ")\u00B2 + (g", sb("4"), "f/\u03C3", sb("4"), ")\u00B2; noise 0.5% (L, M, fourth) and 1.5% (S); gain g", sb("4"), " = 1 (strong) or 0.2 (low)."]);
  bl([hd("Inference. "), "Sequential Bayes factor BF = p(data | four cones) / p(data | three cones); next stimulus = argmax I(model; outcome). Adaptive vs random schedule. M peak calibrated to \u00B10.3 nm; 330 trichromats, 100 carriers per condition."], 0.2);
  y = para(c, y, runs([["Computational framing. ", { bold: true, color: AMBER_DK }], ["Geometry: \u03C1 is the part of a vector outside a subspace. Identifiability: KL information per trial between a carrier and its best trichromat mimic sets the trials any test needs. Generative model: virtual observers. World model: forward model of the eye. Active learning: stimulus by expected information gain.", {}]]), { pt: 22, gap: 0.05 });
  return y;
});

// ================= COLUMN 2: 4 Results (4.1-4.3), Code and data =================
y2 = card(1, y2, "4  Results", (c, y) => {
  y = sub(c, y, "4.1  Why standard stimuli fail");
  y = para(c, y, runs([["A fourth cone 6 nm from M has ", {}], ["\u03C1 = 0.035", { bold: true }], [": only 3.5% of its norm (0.12% of its energy) lies outside the span of S, M, L. A stimulus silent for the standard observer delivers at most ", {}], ["2.8%", { bold: true }], [" fourth-cone contrast (drive limits), but ", {}], ["45%", { bold: true, color: AMBER_DK }], [" of ordinary trichromats leak more than that.", {}]]), { pt: 24 });
  y = img(c, y, "fig1_cone_curves.png", "Cone sensitivity curves for S, M, L and a fourth cone shifted 6 nm from M, with the small orthogonal component shaded", 0.62);
  y = cap(c, y, "Fig. 3. Fourth cone (M + 6 nm) vs standard cones; shaded: its component outside 3-D cone space (\u00D710). Stockman & Rider (2023) model.");
  y = img(c, y, "fig3_leak_vs_signal.png", "Histogram of the largest cone contrast leaked into the stimulus across 2000 virtual observers, compared with the 2.8 percent fourth-cone signal", 0.62);
  y = cap(c, y, "Fig. 4. Largest L, M or S leak of a stimulus silent for the standard observer, 2,000 virtual observers, vs the 2.8% signal. This study.");
  y = sub(c, y, "4.2  Trichromats can mimic carriers");
  y = para(c, y, "Uncalibrated, the best-fitting trichromat reproduces a carrier almost perfectly (0.0004\u20130.0010 nats/trial: 4,500\u201310,700 trials to Bayes factor 100). With the M peak known to \u00B10.3 nm, information per trial rises more than tenfold (6 nm carrier: 0.0006 \u2192 0.0076; 12 nm: 0.0011 \u2192 0.0245).", { pt: 24 });
  y = img(c, y, "fig6_mimic.png", "Scatter plots of a carrier's proportion correct against the best-fitting trichromat's, uncalibrated (points on the diagonal) and calibrated (points scattered)", 0.88);
  y = cap(c, y, "Fig. 5. A 12 nm carrier vs its best-fitting trichromat across 60 stimuli; diagonal = indistinguishable. Typical observer (1 of 8). This study.");
  y = sub(c, y, "4.3  Calibration and adaptive design");
  y = img(c, y, "fig4_detection_vs_calibration.png", "Chart of the percentage of carriers detected against M-cone peak calibration precision, for adaptive and random stimulus selection, with confidence intervals", 0.8);
  return cap(c, y, "Fig. 6. Carriers detected vs M-peak calibration, adaptive vs random schedule; 100 carriers per point, 95% CIs.");
});
y2 = card(1, y2, "Code and data", (c, y) => {
  const q = 2.5; y = para(c, y, "Scan for the repository: README, poster PDF, code, data.", { pt: 22, gap: 0.15 });
  const yy = y; push(() => s.addImage({ path: path.join(__dirname, "qr_repository.png"), x: c.x + (c.w - q) / 2, y: yy, w: q, h: q, altText: "QR code linking to the project repository on GitHub" }));
  return para(c, yy + q + 0.1, "github.com/mehjabinshirin/tetrachromacy-identifiability", { pt: 16, o: { color: MUTED, align: "center" } });
});

// ================= COLUMN 3: 4 Results (continued), 5 Applications, 6 Discussion, 7 Conclusions, 8 Limitations =================
y3 = card(2, y3, "4  Results (continued)", (c, y) => {
  y = sub(c, y, "4.4  ROC of the sequential test");
  y = img(c, y, "fig8_roc.png", "ROC curves of detection rate against false-call rate for adaptive and random stimulus selection, with stars marking Bayes factor 100", 0.78);
  y = cap(c, y, "Fig. 7. ROC of the sequential test (statistic: maximum log10 Bayes factor in 400 trials). Independent run: at BF 100, 82% (6 nm) and 93% (12 nm) detected, no false calls in 330 trichromats. AUC 0.984 and 0.996 vs 0.887 for a random schedule.");
  y = sub(c, y, "4.5  Key findings");
  const tw = (c.w - 0.3) / 2, th = 2.3;
  const tiles = [["45%", "of ordinary trichromats leak more than the 2.8% fourth-cone signal"], ["88% | 90%", "of 6 nm | 12 nm carriers detected with calibration (median 60 | 25 trials)"], ["0 / 330", "false calls in simulated trichromats (95% upper bound 1.1%)"], ["13% \u2192 88%", "carriers detected: random schedule vs adaptive selection (6 nm)"]];
  tiles.forEach((t, i) => { const tx = c.x + (i % 2) * (tw + 0.3), ty = y + Math.floor(i / 2) * (th + 0.25);
    push(() => { s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: tx, y: ty, w: tw, h: th, fill: { color: TINT }, line: { color: BORDER, width: 1.25 }, rectRadius: 0.15 });
      s.addText(t[0], { x: tx + 0.2, y: ty + 0.12, w: tw - 0.4, h: 1.0, fontFace: FONT, fontSize: i === 1 || i === 3 ? 38 : 50, bold: true, color: BAR, margin: 0, valign: "middle", isTextBox: true });
      s.addText(t[1], { x: tx + 0.2, y: ty + 1.1, w: tw - 0.4, h: 1.05, fontFace: FONT, fontSize: 18, color: INK, margin: 0, valign: "top", isTextBox: true }); }); });
  return y + 2 * th + 0.25;
});
y3 = card(2, y3, "5  Applications", (c, y) => {
  y = para(c, y, runs([["Proposed, not tested. ", { bold: true, color: AMBER_DK }], ["Ageing and dementia: colour tests face the same nuisance parameters. One SD of lens density removes 14% of 440 nm light, and one SD of macular pigment 22% (central 2\u00B0), mimicking a blue\u2013yellow deficit. Virtual observers could help separate optical from neural effects.", {}]]), { pt: 23, gap: 0.2 });
  return para(c, y, runs([["Public understanding. ", { bold: true, color: AMBER_DK }], ["Three-primary screens cannot isolate a fourth cone, so online colour quizzes cannot diagnose tetrachromacy.", {}]]), { pt: 23 });
});
y3 = card(2, y3, "6  Discussion", (c, y) => {
  y = para(c, y, "A stimulus tuned to the standard eye cannot be trusted: a trichromat with a slightly displaced M cone can imitate a carrier. Robust design and extra primaries did not help; calibrating the observer's optics and cone peaks, and choosing stimuli by expected information, did. Estimating individual cone sensitivities from colour matches (Shi et al., 2024) is one route to calibration; its M-peak precision needs checking.", { pt: 23, gap: 0.2 });
  return para(c, y, "The test is only as good as its model: a 3 nm calibration bias gave 38% false calls, and 24.5% of observers whose four cones feed three channels were flagged. A positive result is a fourth-cone signal, not proof of 4D colour perception.", { pt: 23 });
});
y3 = card(2, y3, "7  Conclusions", (c, y) => para(c, y, "In simulation, population-averaged metameric screening cannot reliably separate a carrier from a trichromat. Detection becomes feasible only with individual calibration (about \u00B10.3 nm on the M peak) and adaptive stimulus selection. Calibration quality, more than display hardware, limits any multi-primary tetrachromacy test.", { pt: 24 }));
y3 = card(2, y3, "8  Limitations", (c, y) => para(c, y, "Simulation only, no human data. Ideal observer, assumed noise, and calibration assumed available and independent of the fourth cone. The fourth cone is a shifted M-cone template. Low-gain carriers (gain 0.2) were not detected. Device non-idealities not modelled.", { pt: 23 }));
const bottoms = [y1, y2, y3].map(v => (v - GAPC).toFixed(1)); console.log("column bottoms:", bottoms.join(" / "));

// ---------------- footer: references, acknowledgements, corresponding author ----------------
const FY = 42.95, FH = H - M - FY;
s.addShape(pres.shapes.RECTANGLE, { x: M, y: FY, w: W - 2 * M, h: FH, fill: { color: WHITE }, line: { color: BORDER, width: 1.25 } });
const R = (n, t) => ({ text: n + "  ", options: { bold: true, color: AMBER_DK } }), RT = (t, br = true) => ({ text: t, options: { breakLine: br } });
s.addText([{ text: "Main references", options: { bold: true, color: NAVY, breakLine: true } },
  R("[1]"), RT("PubMed Central article PMC2396883 (pmc.ncbi.nlm.nih.gov/articles/PMC2396883). [Authors, title and journal to be added]"),
  R("[2]"), RT("Jordan G, Deeb SS, Bosten JM, Mollon JD (2010) The dimensionality of color vision in carriers of anomalous trichromacy. J Vision 10(8):12."),
  R("[3]"), RT("Stockman A, Rider AT (2023) Formulae for generating standard and individual human cone spectral sensitivities. Color Res Appl 48(6):818\u2013840."),
  R("[4]"), RT("Asano Y, Fairchild MD, Blond\u00E9 L (2016) Individual colorimetric observer model. PLoS ONE 11(2):e0145671.", false)],
  { x: M + 0.4, y: FY + 0.2, w: 15.4, h: FH - 0.3, fontFace: FONT, fontSize: 19, color: INK, margin: 0, valign: "top", isTextBox: true, paraSpaceAfter: 3 });
s.addText([{ text: "Also cited", options: { bold: true, color: NAVY, breakLine: true } },
  { text: "Spitschan M et al. (2017) PNAS 114:12291. Lee J, Jennings N, Srivastava V, Ng R (2024) ACM Trans Graph 43(4):128. Kotani S, Ng R (2025) ICLR, arXiv:2408.16916. Cavagnaro DR et al. (2010) Neural Comput 22:887. Shi K et al. (2024) Opt Express 32(13):23597. Casco-Rodriguez J et al. (2026) bioRxiv.", options: {} }],
  { x: M + 16.2, y: FY + 0.2, w: 8.3, h: FH - 0.3, fontFace: FONT, fontSize: 19, color: INK, margin: 0, valign: "top", isTextBox: true, paraSpaceAfter: 3 });
s.addText([{ text: "Acknowledgements", options: { bold: true, color: NAVY, breakLine: true } },
  { text: "ISCC Student Support Award (Inter-Society Color Council Student Support Grant).", options: { breakLine: true } },
  { text: "Corresponding author", options: { bold: true, color: NAVY, breakLine: true } },
  { text: "Dr. Shiva Ram Male, School of Medical Sciences, University of Hyderabad. Email: shivarammale@uohyd.ac.in", options: {} }],
  { x: M + 24.9, y: FY + 0.2, w: 5.9, h: FH - 0.3, fontFace: FONT, fontSize: 19, color: INK, margin: 0, valign: "top", isTextBox: true, paraSpaceAfter: 3 });

s.addNotes("2-minute pitch: (1) Some women may have four cone types but almost none show 4D colour vision. (2) Testing needs light that changes only the fourth cone, but eyes differ, so light silent for the average eye leaks into the other cones of real eyes: 45% of virtual observers leak more than the 2.8% signal. (3) A trichromat with a slightly displaced M cone can imitate a carrier: thousands of trials without extra information. (4) With the M peak known to about 0.3 nm and stimuli chosen by expected information gain, 88% of 6 nm carriers were detected in a median of 60 trials with no false calls in 330 trichromats. (5) Caveats: simulation with assumed noise and calibration; a 3 nm calibration bias gives 38% false calls; a positive result is a fourth-cone signal, not proof of 4D perception. rho = 0.035 means 3.5% of the norm (0.12% of the energy) lies outside 3-D cone space; do not describe it as 96.5% redundant.");
pres.writeFile({ fileName: path.join(__dirname, OUT + ".pptx") }).then(f => console.log("wrote", f));
