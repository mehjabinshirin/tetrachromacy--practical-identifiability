// Final editable A0-portrait ANAIS 2026 poster (single slide). Run: node build_poster_final.js
const pptxgen = require("pptxgenjs");
const fs = require("fs"), path = require("path");
const FIG = path.join(__dirname, "..", "figures");
const NAVY = "14213D", INK = "1F2937", MUTED = "5B6472", AMBER = "E08A00", AMBER_DK = "A05A00", TINT = "FFF3DC", BG = "EEF1F6", LINE = "D5DAE3", WHITE = "FFFFFF";
const FONT = "Arial", W = 33.11, H = 46.81, M = 1.0, GAP = 0.7, CW = (W - 2 * M - 2 * GAP) / 3;
const X = [M, M + CW + GAP, M + 2 * (CW + GAP)], PAD = 0.45, IN_W = CW - 2 * PAD;
const BODY = 26, SMALL = 21, CARD_T = 36, GAPC = 0.42, LIMIT = 44.0;
function pngSize(f) { const b = fs.readFileSync(path.join(FIG, f)); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) }; }
const pres = new pptxgen();
pres.defineLayout({ name: "A0_PORTRAIT", width: W, height: H }); pres.layout = "A0_PORTRAIT";
pres.title = "Structural identifiability and Bayesian active learning in high-dimensional sensory isolation"; pres.author = "Mehjabin Shirin"; pres.subject = "ANAIS 2026 poster";
const s = pres.addSlide(); s.background = { color: BG };

let OPS = []; const push = fn => OPS.push(fn);
function estH(text, pt, w) { const cpl = Math.max(8, Math.floor(w / (pt * 0.495 / 72))); const lines = text.split("\n").reduce((a, p) => a + Math.max(1, Math.ceil(p.length / cpl)), 0); return lines * pt * 1.22 / 72; }
function card(col, y, title, build, dark = false) {
  OPS = []; const c = { x: X[col] + PAD, y: y + 1.1, w: IN_W };
  const end = build(c, c.y); const h = end - y + 0.15; const ops = OPS;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: X[col], y, w: CW, h, fill: { color: dark ? NAVY : WHITE }, line: { color: dark ? NAVY : LINE, width: 1.25 }, rectRadius: 0.22 });
  s.addText(title, { x: X[col] + PAD, y: y + 0.26, w: IN_W, h: 0.75, fontFace: FONT, fontSize: CARD_T, bold: true, color: dark ? "FFC766" : NAVY, margin: 0, valign: "top", isTextBox: true });
  ops.forEach(f => f()); console.log(title.padEnd(32), "y", y.toFixed(1), "-> bottom", (y + h).toFixed(1));
  return y + h + GAPC;
}
function para(c, y, text, opt = {}) {
  const pt = opt.pt || BODY, h = estH(typeof text === "string" ? text : text.map(r => r.text).join(""), pt, c.w) + 0.08;
  push(() => s.addText(text, Object.assign({ x: c.x, y, w: c.w, h, fontFace: FONT, fontSize: pt, color: INK, margin: 0, valign: "top", isTextBox: true }, opt.o || {})));
  return y + h + (opt.gap === undefined ? 0.2 : opt.gap);
}
function img(c, y, file, alt, wFrac = 1) { const z = pngSize(file), w = c.w * wFrac, h = w * z.h / z.w; push(() => s.addImage({ path: path.join(FIG, file), x: c.x + (c.w - w) / 2, y, w, h, altText: alt })); return y + h + 0.12; }
function runs(parts, base = {}) { return parts.map(p => ({ text: p[0], options: Object.assign({}, base, p[1] || {}) })); }
const B = (t) => [t, { bold: true, color: AMBER_DK }];

// ---------------- header (title preserved) ----------------
const HY = 1.0, HH = 4.4;
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: HY, w: W - 2 * M, h: HH, fill: { color: NAVY }, line: { color: NAVY, width: 0 }, rectRadius: 0.3 });
s.addText("STRUCTURAL IDENTIFIABILITY AND BAYESIAN ACTIVE LEARNING IN HIGH-DIMENSIONAL SENSORY ISOLATION", { x: M + 0.8, y: HY + 0.3, w: W - 2 * M - 1.6, h: 2.1, fontFace: FONT, fontSize: 58, bold: true, color: WHITE, margin: 0, valign: "top", isTextBox: true });
s.addText("A Computational Observer Framework for Human Tetrachromacy", { x: M + 0.8, y: HY + 2.45, w: W - 2 * M - 1.6, h: 0.8, fontFace: FONT, fontSize: 40, bold: true, color: "FFC766", margin: 0, valign: "top", isTextBox: true });
s.addText(runs([["Mehjabin Shirin", { bold: true }], ["\u00B9  (add co-authors)", {}], ["    |    \u00B9School of Medical Sciences, University of Hyderabad, India    |    Annual Nepal AI School (ANAIS 2026)", {}]]), { x: M + 0.8, y: HY + 3.4, w: W - 2 * M - 1.6, h: 0.7, fontFace: FONT, fontSize: 28, color: WHITE, margin: 0, valign: "top", isTextBox: true });

// ---------------- key findings strip ----------------
const KY = HY + HH + 0.35;
s.addText("Key findings (simulation)", { x: M, y: KY, w: 12, h: 0.55, fontFace: FONT, fontSize: 30, bold: true, color: NAVY, margin: 0, valign: "top", isTextBox: true });
{ const tw = (W - 2 * M - 3 * 0.45) / 4, th = 2.6, ty = KY + 0.6;
  const tiles = [["45%", "of ordinary trichromats leak more into the standard cones than the 2.8% fourth-cone signal"], ["88% | 90%", "of 6 nm | 12 nm carriers detected with calibration (median 60 | 25 trials)"], ["0 / 330", "false calls in simulated trichromats (95% upper bound 1.1%)"], ["13% \u2192 88%", "carriers detected: random schedule vs adaptive stimulus selection (6 nm)"]];
  tiles.forEach((t, i) => { const tx = M + i * (tw + 0.45);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: tx, y: ty, w: tw, h: th, fill: { color: TINT }, line: { color: AMBER, width: 1.25 }, rectRadius: 0.18 });
    s.addText(t[0], { x: tx + 0.3, y: ty + 0.15, w: tw - 0.6, h: 1.1, fontFace: FONT, fontSize: i === 1 || i === 3 ? 48 : 58, bold: true, color: AMBER_DK, margin: 0, valign: "middle", isTextBox: true });
    s.addText(t[1], { x: tx + 0.3, y: ty + 1.3, w: tw - 0.6, h: 1.2, fontFace: FONT, fontSize: 21, color: INK, margin: 0, valign: "top", isTextBox: true }); }); }
const Y0 = KY + 0.6 + 2.6 + 0.4;
let y1 = Y0, y2 = Y0, y3 = Y0;

// ================= COLUMN 1: Background, Purpose, AI, Limitations, Applications =================
y1 = card(0, y1, "Background", (c, y) => {
  y = para(c, y, "Heterozygous carriers of anomalous trichromacy can express a fourth cone photopigment through random X-chromosome inactivation, yet functional four-dimensional colour vision is rare (Jordan et al., 2010).");
  y = para(c, y, "Detecting it needs light that drives the fourth cone while L, M and S see no change (silent substitution), which takes more than three primaries. But lens density, macular pigment and cone peaks vary between people, so light silent for the average eye is not silent for real eyes, and a fourth cone close to M is easily confused with that leak.", { gap: 0.25 });
  return img(c, y, "fig9_cone_mosaic_schematic.png", "Schematic cone mosaics: a trichromat with S, M and L cones, and a carrier with an additional fourth cone class", 0.76);
});
y1 = card(0, y1, "Purpose", (c, y) => {
  y = para(c, y, runs([["Aim. ", { bold: true, color: AMBER_DK }], ["To quantify, in simulation, how well a fourth-cone signal can be separated from natural variation in the eye's optics, and what observer calibration and test design are needed for reliable detection.", {}]]));
  return para(c, y, runs([["Objectives. ", { bold: true, color: AMBER_DK }], ["(1) Quantify the fourth-cone signal outside 3-D cone space (\u03C1) and the contrast five primaries can deliver. (2) Measure the leak in virtual observers and how well a trichromat can mimic a carrier. (3) Test calibrated, adaptive Bayesian detection: sensitivity, false calls and failure modes.", {}]]), { pt: 24 });
});
y1 = card(0, y1, "Why this is an AI problem", (c, y) => {
  const items = [["Geometry. ", "\u03C1 is the part of a vector outside a subspace."], ["Identifiability. ", "KL information per trial between a carrier and its best trichromat mimic sets the trials any test needs."],
                 ["Generative model. ", "Virtual observers sampled from a population model."], ["World model. ", "Forward model of the eye; rival models compared by Bayes factor."], ["Active learning. ", "Next stimulus chosen by expected information gain."]];
  for (const [b, t] of items) y = para(c, y, runs([[b, { bold: true, color: AMBER_DK }], [t, {}]]), { pt: 22, gap: 0.15 });
  return y;
});
y1 = card(0, y1, "Limitations", (c, y) => para(c, y, "Simulation only, no human data. Ideal observer, assumed noise, and calibration assumed available and independent of the fourth cone. The fourth cone is a shifted M-cone template. Low-gain carriers (gain 0.2) were not detected. Device non-idealities not modelled.", { pt: 23 }));
y1 = card(0, y1, "Applications and outlook", (c, y) => {
  y = para(c, y, runs([["Proposed, not tested. ", { bold: true, color: AMBER_DK }], ["Ageing and dementia: colour tests face the same nuisance parameters. One population SD of lens density removes 14% of 440 nm light, and one SD of macular pigment 22% (central 2\u00B0), mimicking a blue\u2013yellow deficit. Virtual observers could help separate optical from neural effects.", {}]]), { pt: 23, gap: 0.2 });
  return para(c, y, runs([["Public understanding. ", { bold: true, color: AMBER_DK }], ["Three-primary screens cannot isolate a fourth cone, so online colour quizzes cannot diagnose tetrachromacy.", {}]]), { pt: 23 });
});

// ================= COLUMN 2: Methods, Why standard stimuli fail, Discussion =================
y2 = card(1, y2, "Methods", (c, y) => {
  const steps = [["1  Sample virtual observers", "lens, macular pigment, cone peaks (Asano et al., 2016)"], ["2  Build stimuli", "5 narrow-band primaries; planes silent for assumed M shifts"], ["3  Simulate trials", "3-interval oddity task; ideal observer, assumed noise"], ["4  Compare two models", "calibrated trichromat vs the same plus a fourth cone"], ["5  Choose next stimulus, decide", "expected information gain; stop at BF 100 or 400 trials"]];
  steps.forEach((st, i) => { const yy = y;
    push(() => { s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: c.x, y: yy, w: c.w, h: 1.0, fill: { color: i === 3 ? "FFE2AE" : TINT }, line: { color: AMBER, width: 1.25 }, rectRadius: 0.12 });
      s.addText([{ text: st[0], options: { bold: true, fontSize: 25, color: NAVY, breakLine: true } }, { text: st[1], options: { fontSize: 19, color: INK } }], { x: c.x + 0.25, y: yy + 0.05, w: c.w - 0.5, h: 0.92, fontFace: FONT, margin: 0, valign: "middle", isTextBox: true }); });
    y += 1.0; if (i < 4) { const ay = y; push(() => s.addShape(pres.shapes.DOWN_ARROW, { x: c.x + c.w / 2 - 0.22, y: ay + 0.03, w: 0.44, h: 0.27, fill: { color: MUTED }, line: { color: MUTED, width: 0 } })); y += 0.33; } });
  y += 0.2;
  const sub = (t) => ({ text: t, options: { subscript: true } });
  const bl = (parts, gap = 0.12) => { y = para(c, y, parts.map(p => (typeof p === "string" ? { text: p, options: {} } : p)), { pt: 21, gap }); };
  bl([{ text: "Eye model. ", options: { bold: true, color: AMBER_DK } }, "CIE-2006 cones, lens and macular densities (Stockman & Rider, 2023); R", sub("i"), " = \u222B I(\u03BB) T", sub("i"), "(\u03BB) O(\u03BB) d\u03BB, with O the lens \u00D7 macular transmittance."]);
  bl([{ text: "Observers. ", options: { bold: true, color: AMBER_DK } }, "8 parameters sampled independently (Asano et al., 2016 SDs): lens 18.7%, macular pigment 36.5%, optical density 7\u20139%, cone peaks 1.3\u20132.0 nm."]);
  bl([{ text: "Stimuli. ", options: { bold: true, color: AMBER_DK } }, "Gaussian primaries at 430, 505, 545, 580, 620 nm (FWHM 25 nm). Silent substitution: C", sub("3"), "P w = 0 while maximising c", sub("4"), "\u1D40P w within drive limits (linear programme). Fourth cone: M template shifted 3\u201315 nm."]);
  bl([{ text: "Response. ", options: { bold: true, color: AMBER_DK } }, "d\u2032\u00B2 = \u03A3 (\u2113", sub("k"), "/\u03C3", sub("k"), ")\u00B2 + (g", sub("4"), "f/\u03C3", sub("4"), ")\u00B2; noise 0.5% (L, M, fourth) and 1.5% (S); neural gain g", sub("4"), " = 1 (strong) or 0.2 (low)."]);
  bl([{ text: "Inference. ", options: { bold: true, color: AMBER_DK } }, "Sequential Bayes factor BF = p(data | four cones) / p(data | three cones); next stimulus = argmax I(model; outcome). Adaptive vs random schedule."]);
  bl([{ text: "Calibration and sample. ", options: { bold: true, color: AMBER_DK } }, "M peak known to \u00B10.3 nm (lens, macular similarly). 330 trichromats; 100 carriers per condition."], 0.0);
  return y;
});
y2 = card(1, y2, "Why standard stimuli fail", (c, y) => {
  y = para(c, y, runs([["A fourth cone 6 nm from M has ", {}], ["\u03C1 = 0.035", { bold: true }], [": only 3.5% of its norm (0.12% of its energy) lies outside the span of S, M, L. A stimulus silent for the standard observer delivers at most ", {}], ["2.8%", { bold: true }], [" fourth-cone contrast (drive limits), but ", {}], ["45%", { bold: true, color: AMBER_DK }], [" of ordinary trichromats leak more than that.", {}]]), { pt: 24 });
  y = img(c, y, "fig1_cone_curves.png", "Cone sensitivity curves for S, M, L and a fourth cone shifted 6 nm from M, with the small orthogonal component shaded", 0.66);
  return img(c, y, "fig3_leak_vs_signal.png", "Histogram of the largest cone contrast leaked into the stimulus across 2000 virtual observers, compared with the 2.8 percent fourth-cone signal", 0.66);
});
y2 = card(1, y2, "Discussion", (c, y) => {
  y = para(c, y, "A stimulus tuned to the standard eye cannot be trusted: a trichromat with a slightly displaced M cone can imitate a carrier. Robust design and extra primaries did not help; calibrating the observer's own optics and cone peaks, and choosing each stimulus by expected information, did.", { pt: 24, gap: 0.25 });
  return para(c, y, "The test is only as good as its model: a 3 nm calibration bias gave 38% false calls, and 24.5% of observers whose four cones feed three channels were flagged. A positive result is a fourth-cone signal, not proof of 4D colour perception.", { pt: 24 });
});

// ================= COLUMN 3: Results figures, Conclusion =================
y3 = card(2, y3, "Trichromats can mimic carriers", (c, y) => {
  y = para(c, y, "Uncalibrated, the best-fitting trichromat reproduces a carrier almost perfectly (0.0004\u20130.0010 nats/trial: 4,500\u201310,700 trials to Bayes factor 100). With the M peak known to \u00B10.3 nm, information per trial rises more than tenfold (6 nm carrier: 0.0006 \u2192 0.0076; 12 nm: 0.0011 \u2192 0.0245).", { pt: 24 });
  y = img(c, y, "fig6_mimic.png", "Scatter plots of a carrier's proportion correct against the best-fitting trichromat's, uncalibrated (points on the diagonal) and calibrated (points scattered)", 0.97);
  return para(c, y, "Typical observer (1 of 8 sampled), 12 nm carrier. Points on the diagonal = indistinguishable.", { pt: 19, o: { color: MUTED, italic: true } });
});
y3 = card(2, y3, "Calibration + adaptive design", (c, y) => {
  y = img(c, y, "fig4_detection_vs_calibration.png", "Chart of the percentage of carriers detected against M-cone peak calibration precision, for adaptive and random stimulus selection, with confidence intervals", 0.96);
  return para(c, y, "100 simulated carriers per point, 95% CIs. Halving calibration precision costs about 20 points of detection.", { pt: 19, o: { color: MUTED, italic: true } });
});
y3 = card(2, y3, "ROC of the sequential test", (c, y) => {
  y = img(c, y, "fig8_roc.png", "ROC curves of detection rate against false-call rate for adaptive and random stimulus selection, with stars marking Bayes factor 100", 0.96);
  return para(c, y, "Independent run: at Bayes factor 100, 82% (6 nm) and 93% (12 nm) of carriers detected, no false calls in 330 trichromats. AUC 0.984 and 0.996 vs 0.887 for a random schedule.", { pt: 19, o: { color: MUTED, italic: true } });
});
y3 = card(2, y3, "Conclusion", (c, y) => {
  const h = estH("In simulation, population-averaged metameric screening cannot reliably separate a carrier from a trichromat. Detection becomes feasible only with individual calibration (about \u00B10.3 nm on the M peak) and adaptive stimulus selection. Calibration quality, more than display hardware, limits any multi-primary tetrachromacy test.", 24, c.w) + 0.1;
  push(() => s.addText("In simulation, population-averaged metameric screening cannot reliably separate a carrier from a trichromat. Detection becomes feasible only with individual calibration (about \u00B10.3 nm on the M peak) and adaptive stimulus selection. Calibration quality, more than display hardware, limits any multi-primary tetrachromacy test.", { x: c.x, y, w: c.w, h, fontFace: FONT, fontSize: 24, color: WHITE, margin: 0, valign: "top", isTextBox: true }));
  return y + h;
}, true);
console.log("column bottoms:", (y1 - GAPC).toFixed(1), (y2 - GAPC).toFixed(1), (y3 - GAPC).toFixed(1), "limit", LIMIT);

// ---------------- footer ----------------
const FY = 44.2, FH = H - M - FY;
s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: FY, w: W - 2 * M, h: FH, fill: { color: WHITE }, line: { color: LINE, width: 1.25 }, rectRadius: 0.2 });
s.addText([{ text: "References  ", options: { bold: true, color: NAVY } }, { text: "Stockman & Rider (2023) Color Res Appl; Asano, Fairchild & Blond\u00E9 (2016) PLoS ONE 11:e0145671; Jordan, Deeb, Bosten & Mollon (2010) J Vision 10(8):12; Spitschan et al. (2017) PNAS 114:12291; Lee, Jennings, Srivastava & Ng (2024) ACM Trans Graph 43(4):128; Kotani & Ng (2025) ICLR, arXiv:2408.16916; Cavagnaro et al. (2010) Neural Comput 22:887; Casco-Rodriguez et al. (2026) bioRxiv.", options: { color: INK } }], { x: M + 0.45, y: FY + 0.2, w: 19.6, h: FH - 0.3, fontFace: FONT, fontSize: 18, margin: 0, valign: "top", isTextBox: true });
s.addText([{ text: "Acknowledgements  ", options: { bold: true, color: NAVY } }, { text: "[add funding and support]", options: { color: MUTED, breakLine: true } }, { text: "Correspondence  ", options: { bold: true, color: NAVY } }, { text: "[add name and email]", options: { color: MUTED, breakLine: true } }, { text: "Code and data  ", options: { bold: true, color: NAVY } }, { text: "available from the author (repository to be made public after review)", options: { color: MUTED } }], { x: M + 20.5, y: FY + 0.2, w: 8.4, h: FH - 0.3, fontFace: FONT, fontSize: 19, margin: 0, valign: "top", isTextBox: true });
s.addShape(pres.shapes.RECTANGLE, { x: W - M - 1.6, y: FY + 0.18, w: 1.3, h: 1.3, fill: { color: BG }, line: { color: LINE, width: 1, dashType: "dash" } });
s.addText("QR code\n(add when public)", { x: W - M - 1.6, y: FY + 0.18, w: 1.3, h: 1.3, fontFace: FONT, fontSize: 12, color: MUTED, align: "center", valign: "middle", margin: 0, isTextBox: true });

s.addNotes("2-minute pitch: (1) Some women may have four cone types but almost none show 4D colour vision. (2) Testing needs light that changes only the fourth cone, but eyes differ, so light silent for the average eye leaks into the other cones of real eyes: 45% of virtual observers leak more than the 2.8% signal. (3) A trichromat with a slightly displaced M cone can imitate a carrier: thousands of trials without extra information. (4) With the M peak known to about 0.3 nm and stimuli chosen by expected information gain, 88% of 6 nm carriers were detected in a median of 60 trials with no false calls in 330 trichromats. (5) Caveats: simulation with assumed noise and calibration; a 3 nm calibration bias gives 38% false calls; a positive result is a fourth-cone signal, not proof of 4D perception. Note: rho = 0.035 means 3.5% of the norm (0.12% of the energy) lies outside 3-D cone space; do not describe it as 96.5% redundant.");
pres.writeFile({ fileName: path.join(__dirname, "ANAIS2026_poster_final.pptx") }).then(f => console.log("wrote", f));
