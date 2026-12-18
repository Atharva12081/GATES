import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const workspaceDir = "/Users/atharva/Desktop/AI4S";
const defenseDir = path.join(workspaceDir, "defense_2026_10_30");
const buildDir = path.join(defenseDir, ".deck-build");
const finalPath = path.join(defenseDir, "FINAL_DEFENSE_DECK.pptx");
const skillDir = "/Users/atharva/.codex/plugins/cache/openai-primary-runtime/presentations/26.1025.11240/skills/presentations";
const pythonExecutable = "/Users/atharva/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3";
const { applyPresentationChartFont, finalizePresentation } = await import(
  pathToFileURL(path.join(skillDir, "container_tools/artifact_tool_utils.mjs")).href,
);

const C = {
  ink: "#071C26",
  ink2: "#0B2B38",
  cyan: "#43D6D1",
  cyan2: "#0AA7A7",
  amber: "#FFB547",
  green: "#76E6A7",
  red: "#FF756F",
  white: "#F7FBFC",
  mist: "#D7E7EB",
  muted: "#8FAAB4",
  panel: "#113844",
  line: "#27535E",
  gray: "#5F7983",
};
const FONT = "Arial";
const W = 1280;
const H = 720;

await fs.mkdir(buildDir, { recursive: true });

const deck = Presentation.create({ slideSize: { width: W, height: H } });

function shape(slide, geometry, position, fill, line = { fill: "none", width: 0 }) {
  return slide.shapes.add({ geometry, position, fill, line });
}

function text(slide, value, position, style = {}, name = undefined) {
  const box = slide.shapes.add({
    geometry: "textbox",
    name,
    position,
    fill: "none",
    line: { fill: "none", width: 0 },
  });
  box.text = value;
  box.text.style = {
    typeface: FONT,
    fontSize: 20,
    color: C.white,
    verticalAlignment: "middle",
    ...style,
  };
  return box;
}

function baseSlide(title, kicker, page) {
  const slide = deck.slides.add();
  slide.background.fill = C.ink;
  shape(slide, "rect", { left: 0, top: 0, width: 10, height: H }, C.cyan);
  text(slide, kicker.toUpperCase(), { left: 64, top: 35, width: 520, height: 22 }, {
    fontSize: 12, bold: true, color: C.cyan, characterSpacing: 2,
  });
  text(slide, title, { left: 64, top: 66, width: 1085, height: 64 }, {
    fontSize: 34, bold: true, color: C.white,
  }, `slide-${page}-title`);
  shape(slide, "rect", { left: 64, top: 137, width: 1152, height: 1 }, C.line);
  text(slide, String(page).padStart(2, "0"), { left: 1160, top: 36, width: 55, height: 24 }, {
    fontSize: 12, bold: true, color: C.muted, alignment: "right",
  });
  return slide;
}

function footer(slide, value) {
  text(slide, value, { left: 64, top: 678, width: 1100, height: 18 }, {
    fontSize: 10, color: C.muted,
  });
}

function pill(slide, value, x, y, w, fill = C.panel, color = C.mist) {
  shape(slide, "roundRect", { left: x, top: y, width: w, height: 32 }, fill, { fill: C.line, width: 1 });
  text(slide, value, { left: x + 10, top: y + 2, width: w - 20, height: 28 }, {
    fontSize: 12, bold: true, color, alignment: "center",
  });
}

function metric(slide, x, y, w, value, label, accent = C.cyan) {
  shape(slide, "roundRect", { left: x, top: y, width: w, height: 118 }, C.ink2, { fill: C.line, width: 1 });
  text(slide, value, { left: x + 18, top: y + 15, width: w - 36, height: 47 }, {
    fontSize: 34, bold: true, color: accent,
  });
  text(slide, label, { left: x + 18, top: y + 66, width: w - 36, height: 36 }, {
    fontSize: 13, color: C.mist,
  });
}

function callout(slide, x, y, w, h, headline, body, accent = C.cyan) {
  shape(slide, "roundRect", { left: x, top: y, width: w, height: h }, C.ink2, { fill: C.line, width: 1 });
  shape(slide, "rect", { left: x, top: y, width: 5, height: h }, accent);
  text(slide, headline, { left: x + 22, top: y + 13, width: w - 40, height: 29 }, {
    fontSize: 17, bold: true, color: accent,
  });
  text(slide, body, { left: x + 22, top: y + 47, width: w - 40, height: h - 58 }, {
    fontSize: 14, color: C.mist, verticalAlignment: "top",
  });
}

async function imageBytes(relativePath) {
  const bytes = await fs.readFile(path.join(defenseDir, relativePath));
  return bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength);
}

function note(slide, script, sources) {
  slide.speakerNotes.text = `${script}\n\nSources:\n${sources.map((s) => `- ${s}`).join("\n")}`;
  slide.speakerNotes.setVisible(true);
}

// 1 — cover
{
  const slide = deck.slides.add();
  slide.background.fill = C.ink;
  shape(slide, "rect", { left: 0, top: 0, width: 18, height: H }, C.cyan);
  shape(slide, "ellipse", { left: 840, top: -150, width: 590, height: 590 }, "#0D4A55", { fill: "none", width: 0 });
  shape(slide, "ellipse", { left: 980, top: 20, width: 370, height: 370 }, C.ink2, { fill: C.cyan2, width: 3 });
  shape(slide, "ellipse", { left: 1095, top: 135, width: 140, height: 140 }, C.amber, { fill: "none", width: 0 });
  text(slide, "GATES-ACT", { left: 76, top: 132, width: 740, height: 92 }, {
    fontSize: 60, bold: true, color: C.white,
  });
  text(slide, "Choose the next neural-assay measurement.\nKnow when not to stop.", { left: 80, top: 237, width: 760, height: 118 }, {
    fontSize: 29, color: C.mist, verticalAlignment: "top",
  });
  shape(slide, "rect", { left: 80, top: 390, width: 170, height: 5 }, C.cyan);
  text(slide, "FINAL DEFENSE · 30 OCTOBER 2026", { left: 80, top: 418, width: 530, height: 34 }, {
    fontSize: 14, bold: true, color: C.cyan, characterSpacing: 1,
  });
  text(slide, "Offline evidence replay · Frozen results · Fail-closed release", { left: 80, top: 470, width: 720, height: 34 }, {
    fontSize: 17, color: C.white,
  });
  text(slide, "A measurement-prioritization system, not a claim of autonomous experimentation", { left: 80, top: 635, width: 1030, height: 28 }, {
    fontSize: 12, color: C.muted,
  });
  note(slide,
    "Neural organ-on-chip assays create a dose-by-time grid. GATES-ACT asks one narrow question: given what has been measured, which scheduled response should be measured next?",
    ["Local canonical release manifest: artifacts/act/release_readiness/RELEASE_MANIFEST.json"],
  );
}

// 2 — problem
{
  const slide = baseSlide("A 32-cell assay grid. A 16-cell observation budget.", "The laboratory decision", 2);
  text(slide, "8 dose ranks", { left: 66, top: 171, width: 190, height: 28 }, { fontSize: 16, bold: true, color: C.cyan });
  text(slide, "4 scheduled days", { left: 66, top: 202, width: 190, height: 28 }, { fontSize: 16, bold: true, color: C.amber });
  text(slide, "The policy sees the past and present. Never a future day.", { left: 66, top: 251, width: 270, height: 78 }, { fontSize: 19, color: C.white, verticalAlignment: "top" });
  pill(slide, "1 vehicle + 3 treated / day", 66, 354, 260, C.ink2, C.mist);
  pill(slide, "16 observed", 66, 402, 125, "#174B4D", C.green);
  pill(slide, "16 hidden", 201, 402, 125, "#3D3540", C.amber);
  const gx = 390, gy = 180, cell = 57, gap = 9;
  for (let r = 0; r < 4; r += 1) {
    text(slide, `D${[0, 3, 7, 14][r]}`, { left: gx - 55, top: gy + r * (cell + gap) + 12, width: 45, height: 28 }, { fontSize: 12, bold: true, color: C.muted, alignment: "right" });
    for (let c = 0; c < 8; c += 1) {
      const observed = c === 0 || c === 2 || c === 5 || c === 7;
      shape(slide, "roundRect", { left: gx + c * (cell + gap), top: gy + r * (cell + gap), width: cell, height: cell }, observed ? "#174B4D" : "#283843", { fill: observed ? C.green : C.gray, width: 1 });
      text(slide, c === 0 ? "V" : String(c), { left: gx + c * (cell + gap), top: gy + r * (cell + gap) + 13, width: cell, height: 28 }, { fontSize: 13, bold: true, color: observed ? C.green : C.muted, alignment: "center" });
    }
  }
  callout(slide, 390, 474, 520, 135, "Goal", "Protect biologically meaningful effects while predicting the hidden responses well enough to guide the next scheduled measurement.");
  callout(slide, 938, 474, 276, 135, "Boundary", "No claim that replayed hidden cells are wells physically eliminated from a plate.", C.amber);
  footer(slide, "Benchmark v3 · fixed 16/32 response-cell budget");
  note(slide,
    "The fixed budget observes one vehicle and three treated cells per day. The objective is protected effect recall plus hidden-response prediction, under legal chronological visibility.",
    ["Local benchmark implementation: src/gates_act/benchmark_v3.py", "Local canonical evidence: artifacts/act/canonical/core_evidence.json"],
  );
}

// 3 — method
{
  const slide = baseSlide("Conditional maximum variance, updated after every choice", "The method", 3);
  const xs = [72, 316, 560, 804, 1048];
  const labels = [
    ["01", "Anchor", "Require the vehicle cell"],
    ["02", "Score", "Variance per unit cost"],
    ["03", "Choose", "Highest legal candidate"],
    ["04", "Update", "Condition covariance"],
    ["05", "Repeat", "Avoid redundant cells"],
  ];
  labels.forEach(([n, h, b], i) => {
    shape(slide, "ellipse", { left: xs[i], top: 210, width: 78, height: 78 }, i === 0 ? C.amber : C.cyan, { fill: "none", width: 0 });
    text(slide, n, { left: xs[i], top: 228, width: 78, height: 38 }, { fontSize: 20, bold: true, color: C.ink, alignment: "center" });
    text(slide, h, { left: xs[i] - 12, top: 311, width: 104, height: 28 }, { fontSize: 17, bold: true, color: C.white, alignment: "center" });
    text(slide, b, { left: xs[i] - 50, top: 347, width: 180, height: 55 }, { fontSize: 13, color: C.muted, alignment: "center", verticalAlignment: "top" });
    if (i < 4) text(slide, "→", { left: xs[i] + 115, top: 225, width: 70, height: 42 }, { fontSize: 29, color: C.line, alignment: "center" });
  });
  callout(slide, 122, 471, 486, 125, "Equal costs", "The released benchmark uses equal cell costs, so the ranking reduces to conditional posterior variance.");
  callout(slide, 646, 471, 486, 125, "Not high-dose-first", "Selection is uncertainty-driven and conditioned on what is already observed. It makes no monotonic dose assumption.", C.amber);
  footer(slide, "Selector source · src/gates_act/policies.py");
  note(slide,
    "At each scheduled day, the vehicle anchor is mandatory. The selector chooses the treated cell with greatest conditional posterior variance per cost, updates covariance, and chooses again.",
    ["Local selector implementation: src/gates_act/policies.py", "Local frozen policy summary: artifacts/act/canonical/core_evidence.json"],
  );
}

// 4 — replay success
{
  const slide = baseSlide("A matched replay makes the decision inspectable", "Offline evidence replay", 4);
  const img = await imageBytes("LIVE_DEMO/demo_success.png");
  shape(slide, "roundRect", { left: 64, top: 158, width: 726, height: 478 }, C.white, { fill: C.line, width: 1 });
  slide.images.add({ blob: img, contentType: "image/png", alt: "GATES-ACT offline replay showing the held-out TCEP success case", fit: "contain", position: { left: 73, top: 167, width: 708, height: 460 } });
  callout(slide, 826, 171, 389, 128, "Legal visibility", "Observed cells are blue. The current choice is green. Future cells stay hidden.");
  callout(slide, 826, 320, 389, 128, "Matched comparator", "The fixed sentinel uses the same run, the same round, and the same observation budget.", C.amber);
  callout(slide, 826, 469, 389, 150, "Selection rule disclosed", "Largest positive round-2 recall difference versus fixed within the Tipping cohort; ties resolved by run_id.", C.green);
  footer(slide, "Descriptive case, selected by a deterministic rule · headline result uses all 76 groups");
  note(slide,
    "This TCEP example illustrates the mechanism. It was selected by a declared rule and is not the headline estimate. The interface labels observed, selected, future, and hidden cells.",
    ["Generated bundle: defense_2026_10_30/LIVE_DEMO/data.json", "Frozen source tables listed with SHA-256 hashes inside the demo"],
  );
}

// 5 — headline results
{
  const slide = baseSlide("The clearest gain is protected-effect recall", "Verified held-out results", 5);
  metric(slide, 66, 166, 220, "76", "held-out external compound groups");
  metric(slide, 304, 166, 220, "97.87%", "group-weighted protected recall", C.green);
  metric(slide, 542, 166, 220, "0.334", "hidden-response NRMSE", C.amber);
  metric(slide, 780, 166, 220, "32.04%", "effect-call precision", C.red);
  metric(slide, 1018, 166, 196, "16 / 32", "observed response cells", C.cyan);
  shape(slide, "roundRect", { left: 66, top: 314, width: 770, height: 323 }, C.white, { fill: C.line, width: 1 });
  const chart = slide.charts.add("bar", {
    position: { left: 92, top: 344, width: 710, height: 255 },
    title: "Protected recall by acquisition policy",
    categories: ["Fixed", "Random", "Risk-sensitive", "Cond. max variance"],
    series: [{ name: "Recall", values: [95.41, 96.20, 97.47, 97.87], fill: C.cyan2 }],
    hasLegend: false,
    dataLabels: { showValue: true, position: "outEnd", numberFormatCode: "0.00", textStyle: { fontSize: 12, bold: true, fill: C.ink } },
    xAxis: { min: 92, max: 100, majorUnit: 2, textStyle: { fontSize: 11, fill: C.gray }, majorGridlines: { fill: "#D8E2E5", width: 1 } },
    yAxis: { textStyle: { fontSize: 12, fill: C.ink } },
    titleTextStyle: { fontSize: 15, bold: true, fill: C.ink },
  });
  applyPresentationChartFont(chart, { fontFamily: FONT });
  callout(slide, 866, 314, 348, 145, "+2.46 points vs fixed", "Paired 95% interval: +0.94 to +4.08 points. Two-sided paired p = 0.00187.", C.green);
  callout(slide, 866, 477, 348, 160, "+1.67 points vs random", "Paired 95% interval: +0.48 to +2.86 points. Advantage over maximin and risk-sensitive remains unresolved.", C.amber);
  footer(slide, "All values come from the frozen canonical core evidence");
  note(slide,
    "Across 76 held-out external groups, recall reaches 97.87 percent. The paired gains over fixed and random are above zero. Precision is 32.04 percent, so the system is deliberately conservative and produces false-positive effect calls.",
    ["Local canonical evidence: artifacts/act/canonical/core_evidence.json", "Local paired tables: artifacts/act/final/paired_recall_comparisons.csv"],
  );
}

// 6 — fail closed
{
  const slide = baseSlide("Candidate stopping failed. The release gate did not.", "Trust by construction", 6);
  const img = await imageBytes("LIVE_DEMO/demo_failure.png");
  shape(slide, "roundRect", { left: 64, top: 158, width: 690, height: 468 }, C.white, { fill: C.line, width: 1 });
  slide.images.add({ blob: img, contentType: "image/png", alt: "GATES-ACT offline replay showing a stopping failure and released abstention", fit: "contain", position: { left: 72, top: 167, width: 674, height: 450 } });
  metric(slide, 791, 171, 197, "3", "candidate validation stops", C.amber);
  metric(slide, 1007, 171, 207, "2", "unsafe candidate stops", C.red);
  callout(slide, 791, 318, 423, 126, "98.3% upper bound", "Exact one-sided 95% upper bound on unsafe-stop risk. The evidence cannot authorize stopping.", C.red);
  callout(slide, 791, 464, 423, 154, "Released action", "COMPLETE or ABSTAIN. Early stopping is disabled; the negative result remains visible in the product and deck.", C.green);
  footer(slide, "Domoic Acid replay · candidate STOP at day 7 · released decision ABSTAIN");
  note(slide,
    "Two of three candidate validation stops were unsafe. Therefore early stopping is disabled. The release can complete the scheduled measurement program or abstain, but it cannot terminate early.",
    ["Local stopping evidence: artifacts/act/canonical/core_evidence.json", "Local release manifest: artifacts/act/release_readiness/RELEASE_MANIFEST.json"],
  );
}

// 7 — nonmonotonic
{
  const slide = baseSlide("Lower-dose excitation can precede high-dose collapse", "External mechanistic warning", 7);
  text(slide, "Candidate Y · published cortical network response", { left: 67, top: 164, width: 600, height: 30 }, { fontSize: 16, bold: true, color: C.mist });
  const doses = ["1 µM", "3 µM", "10 µM", "≥30 µM"];
  const states = ["Excitation", "Excitation", "Suppression", "Disintegration"];
  const colors = [C.green, C.green, C.amber, C.red];
  doses.forEach((d, i) => {
    const x = 67 + i * 276;
    text(slide, d, { left: x, top: 220, width: 230, height: 38 }, { fontSize: 21, bold: true, color: C.white, alignment: "center" });
    shape(slide, "rect", { left: x + 104, top: 270, width: 22, height: 108 + i * 30 }, colors[i]);
    shape(slide, "ellipse", { left: x + 78, top: 250 + i * 30, width: 74, height: 74 }, colors[i], { fill: C.ink, width: 4 });
    text(slide, states[i], { left: x, top: 432, width: 230, height: 38 }, { fontSize: 15, bold: true, color: colors[i], alignment: "center" });
  });
  callout(slide, 67, 520, 540, 112, "Why it matters", "A generic high-dose-first design can miss lower-dose activation before suppression or network failure.", C.amber);
  callout(slide, 641, 520, 573, 112, "Claim boundary", "This paper motivates dose coverage. It is not an independent validation of GATES-ACT.", C.cyan);
  footer(slide, "Rockley et al. · external mechanistic evidence only");
  note(slide,
    "Rockley candidate Y showed increased burst activity at one and three micromolar, suppression at ten, and network disintegration at higher doses. This is a failure mode for monotonic assumptions, not a GATES validation result.",
    ["Rockley et al. evidence record summarized in research/external_validation_audit.md", "Claim classification: mechanistic evidence, not category-A independent confirmation"],
  );
}

// 8 — workflow and cost
{
  const slide = baseSlide("Useful today: prioritize the next scheduled measurement", "Laboratory workflow", 8);
  const steps = [
    ["OBSERVE", "Record cells legally available at the current day", C.cyan],
    ["RANK", "Recommend the next nonredundant response cell", C.green],
    ["REPORT", "Expose hidden cells, comparator, and uncertainty", C.amber],
    ["GATE", "Complete the program or abstain", C.red],
  ];
  steps.forEach(([h, b, color], i) => {
    const x = 67 + i * 286;
    shape(slide, "roundRect", { left: x, top: 201, width: 244, height: 197 }, C.ink2, { fill: C.line, width: 1 });
    text(slide, `0${i + 1}`, { left: x + 18, top: 219, width: 48, height: 31 }, { fontSize: 14, bold: true, color });
    text(slide, h, { left: x + 18, top: 264, width: 208, height: 34 }, { fontSize: 20, bold: true, color });
    text(slide, b, { left: x + 18, top: 310, width: 208, height: 66 }, { fontSize: 14, color: C.mist, verticalAlignment: "top" });
  });
  callout(slide, 67, 461, 546, 142, "What is demonstrated", "Retrospective measurement prioritization under a fixed observation budget, with a visible abstention path.", C.green);
  callout(slide, 647, 461, 567, 142, "What is not demonstrated", "No physical well savings, instrument-session savings, automated plate layout, or prospective early termination.", C.red);
  footer(slide, "Release manifest records actual_session_savings = 0");
  note(slide,
    "The defensible value proposition is prioritization, not physical savings. The replay hides existing measurements; it does not prove that plates, wells, or instrument sessions can be removed.",
    ["Local release manifest: artifacts/act/release_readiness/RELEASE_MANIFEST.json", "Local cost audit: artifacts/act/release_readiness/COST_CLAIM_AUDIT.md"],
  );
}

// 9 — validation boundary
{
  const slide = baseSlide("No eligible independent confirmation data found", "Validation boundary", 9);
  text(slide, "Frozen eligibility contract", { left: 67, top: 171, width: 360, height: 32 }, { fontSize: 19, bold: true, color: C.cyan });
  const contract = ["Per-well identity", "Multiple concentrations", "Four repeated times", "Matched controls", "Multiple biological experiments"];
  contract.forEach((v, i) => {
    shape(slide, "ellipse", { left: 70, top: 228 + i * 55, width: 26, height: 26 }, C.cyan, { fill: "none", width: 0 });
    text(slide, "✓", { left: 70, top: 226 + i * 55, width: 26, height: 26 }, { fontSize: 14, bold: true, color: C.ink, alignment: "center" });
    text(slide, v, { left: 112, top: 224 + i * 55, width: 300, height: 34 }, { fontSize: 16, color: C.white });
  });
  const rows = [
    ["Kapucu", "Partial stress test", C.amber],
    ["Pavlinek", "Partial stress test", C.amber],
    ["Bradley", "No public replicate rows", C.red],
    ["Rockley", "Mechanistic warning", C.cyan],
  ];
  rows.forEach(([name, status, color], i) => {
    const y = 194 + i * 91;
    shape(slide, "roundRect", { left: 499, top: y, width: 715, height: 72 }, C.ink2, { fill: C.line, width: 1 });
    text(slide, name, { left: 522, top: y + 16, width: 210, height: 38 }, { fontSize: 18, bold: true, color });
    text(slide, status, { left: 756, top: y + 16, width: 430, height: 38 }, { fontSize: 16, color: C.mist });
  });
  callout(slide, 499, 577, 715, 77, "Next test is frozen", "Evaluate once on a genuinely independent row-level dose-time release, without policy revision.", C.green);
  footer(slide, "Transparent absence of data is stronger than relabeling partial evidence as validation");
  note(slide,
    "The external search found no public dataset meeting all five requirements. Partial datasets can stress specific components, but they cannot support a category-A independent confirmation claim.",
    ["Local independent evidence audit: research/external_validation_audit.md", "Frozen validation contract: artifacts/act/external_validation/EXTERNAL_VALIDATION_CONTRACT.md"],
  );
}

// 10 — close
{
  const slide = baseSlide("A narrow contribution, made testable and fail-closed", "Contribution", 10);
  text(slide, "GATES-ACT chooses the next longitudinal neural-assay measurement under a fixed observation budget.", { left: 68, top: 176, width: 1080, height: 78 }, { fontSize: 27, bold: true, color: C.white, verticalAlignment: "top" });
  callout(slide, 68, 293, 348, 174, "MEASURABLE", "Improves protected-effect recall over fixed and random schedules on 76 held-out groups.", C.green);
  callout(slide, 446, 293, 348, 174, "INSPECTABLE", "Shows legal visibility, hidden truth, matched baselines, and deterministic case selection.", C.cyan);
  callout(slide, 824, 293, 348, 174, "FAIL-CLOSED", "Disables early stopping when validation evidence is unsafe, preserving abstention.", C.amber);
  shape(slide, "roundRect", { left: 68, top: 512, width: 1104, height: 102 }, "#174B4D", { fill: C.green, width: 1 });
  text(slide, "NEXT SCIENTIFIC STEP", { left: 92, top: 526, width: 260, height: 24 }, { fontSize: 12, bold: true, color: C.green, characterSpacing: 1 });
  text(slide, "One preregistered evaluation on eligible independent row-level data. No retuning.", { left: 92, top: 556, width: 1024, height: 39 }, { fontSize: 20, bold: true, color: C.white });
  footer(slide, "Measurement prioritization today · prospective confirmation next");
  note(slide,
    "The contribution is measurement prioritization under a fixed budget. It is credible because the gain is paired, the replay is inspectable, and the unsafe stopping result is preserved rather than hidden.",
    ["Local canonical evidence: artifacts/act/canonical/core_evidence.json", "Local release manifest: artifacts/act/release_readiness/RELEASE_MANIFEST.json"],
  );
}

// 11 — rubric appendix
{
  const slide = baseSlide("Two official rubrics, one coherent defense", "Appendix · judging", 11);
  const left = ["Scientific rigor · 30", "Novelty · 30", "Impact · 20", "Clarity · 10", "Reproducibility · 10"];
  const right = ["Technical innovation · 30", "Implementation effectiveness · 25", "Practical applicability · 20", "Completeness · 15", "Interpretability / trust · 10"];
  text(slide, "KAGGLE COMPETITION PAGE", { left: 68, top: 169, width: 500, height: 30 }, { fontSize: 14, bold: true, color: C.cyan });
  text(slide, "ORGANIZER FINAL PAGE", { left: 668, top: 169, width: 500, height: 30 }, { fontSize: 14, bold: true, color: C.amber });
  [left, right].forEach((items, col) => {
    items.forEach((v, i) => {
      const x = col === 0 ? 68 : 668;
      const y = 222 + i * 73;
      shape(slide, "roundRect", { left: x, top: y, width: 506, height: 54 }, C.ink2, { fill: C.line, width: 1 });
      text(slide, v, { left: x + 18, top: y + 10, width: 470, height: 34 }, { fontSize: 16, bold: true, color: col === 0 ? C.mist : C.white });
    });
  });
  footer(slide, "Internal score audit uses both rubrics; neither is represented as a predicted judge score");
  note(slide,
    "The Kaggle page and organizer page publish different but compatible weighting schemes. The package audits both and does not convert its internal assessment into a prediction of final judging.",
    ["Official Kaggle competition page, accessed 29 Oct 2026", "Official Gates Foundation challenge page, accessed 29 Oct 2026", "Local audit: defense_2026_10_30/FINALIST_SCORE_AUDIT.md"],
  );
}

// 12 — provenance
{
  const slide = baseSlide("Compound-grouped splits keep fresh test outcomes sealed", "Appendix · provenance", 12);
  const stages = [
    ["RAW", "Source assay rows", C.muted],
    ["GROUP", "Compound identity", C.cyan],
    ["FIT", "Training groups", C.green],
    ["CALIBRATE", "Validation groups", C.amber],
    ["TEST", "Fresh groups", C.red],
  ];
  stages.forEach(([h, b, color], i) => {
    const x = 67 + i * 230;
    shape(slide, "roundRect", { left: x, top: 213, width: 194, height: 151 }, C.ink2, { fill: color, width: 2 });
    text(slide, h, { left: x + 14, top: 232, width: 166, height: 29 }, { fontSize: 16, bold: true, color, alignment: "center" });
    text(slide, b, { left: x + 14, top: 278, width: 166, height: 56 }, { fontSize: 14, color: C.white, alignment: "center", verticalAlignment: "top" });
    if (i < 4) text(slide, "→", { left: x + 196, top: 264, width: 34, height: 36 }, { fontSize: 21, color: C.line, alignment: "center" });
  });
  callout(slide, 67, 420, 535, 165, "Fresh test exclusions", "No selection, fitting, calibration, threshold setting, policy ranking, or acceptance gate may use fresh test outcomes.", C.red);
  callout(slide, 635, 420, 579, 165, "Chronological visibility", "Within a run, the selector can use only cells available at the current scheduled time. Future outcomes remain hidden.", C.cyan);
  footer(slide, "Group split key · source + compound identity");
  note(slide,
    "The benchmark groups by compound identity. Fresh test outcomes are excluded from selection, model fitting, calibration, and gates. Within a replay, only chronologically legal cells are visible.",
    ["Local benchmark implementation: src/gates_act/benchmark_v3.py", "Local provenance report: artifacts/act/release_readiness/LEAKAGE_AUDIT.md"],
  );
}

// 13 — intervals
{
  const slide = baseSlide("Strongest claim: better than fixed and random", "Appendix · paired uncertainty", 13);
  shape(slide, "roundRect", { left: 67, top: 165, width: 800, height: 449 }, C.white, { fill: C.line, width: 1 });
  const chart = slide.charts.add("bar", {
    position: { left: 92, top: 203, width: 730, height: 355 },
    title: "Paired recall difference vs conditional maximum variance",
    categories: ["Fixed", "Random", "Maximin", "Risk-sensitive"],
    series: [{ name: "Percentage points", values: [2.459, 1.666, 0.508, 0.399], fill: C.cyan2 }],
    hasLegend: false,
    dataLabels: { showValue: true, position: "outEnd", numberFormatCode: "0.00", textStyle: { fontSize: 12, bold: true, fill: C.ink } },
    xAxis: { min: 0, max: 3, majorUnit: 0.5, textStyle: { fontSize: 11, fill: C.gray }, majorGridlines: { fill: "#D8E2E5", width: 1 } },
    yAxis: { textStyle: { fontSize: 12, fill: C.ink } },
    titleTextStyle: { fontSize: 15, bold: true, fill: C.ink },
  });
  applyPresentationChartFont(chart, { fontFamily: FONT });
  callout(slide, 899, 178, 315, 119, "Fixed", "95% CI: +0.94 to +4.08 points", C.green);
  callout(slide, 899, 315, 315, 119, "Random", "95% CI: +0.48 to +2.86 points", C.green);
  callout(slide, 899, 452, 315, 149, "Adaptive baselines", "Intervals versus maximin and risk-sensitive cross zero. No superiority claim.", C.amber);
  footer(slide, "Paired bootstrap intervals · exact values preserved in canonical tables");
  note(slide,
    "The paired intervals support claims against fixed and random. They do not establish superiority over maximin or the risk-sensitive policy.",
    ["Local paired comparisons: artifacts/act/final/paired_recall_comparisons.csv", "Local canonical evidence: artifacts/act/canonical/core_evidence.json"],
  );
}

// 14 — stopping evidence
{
  const slide = baseSlide("Three stops cannot establish a safe stopping policy", "Appendix · stopping", 14);
  const cards = [
    ["STOP 1", "Safe", C.green],
    ["STOP 2", "Unsafe", C.red],
    ["STOP 3", "Unsafe", C.red],
  ];
  cards.forEach(([n, s, color], i) => {
    const x = 122 + i * 366;
    shape(slide, "roundRect", { left: x, top: 210, width: 300, height: 174 }, C.ink2, { fill: color, width: 2 });
    text(slide, n, { left: x + 18, top: 232, width: 264, height: 34 }, { fontSize: 15, bold: true, color: C.muted, alignment: "center" });
    text(slide, s, { left: x + 18, top: 282, width: 264, height: 60 }, { fontSize: 31, bold: true, color, alignment: "center" });
  });
  text(slide, "59", { left: 176, top: 451, width: 160, height: 75 }, { fontSize: 52, bold: true, color: C.amber, alignment: "center" });
  text(slide, "consecutive zero-failure validation stops needed before the release gate could pass", { left: 357, top: 448, width: 720, height: 82 }, { fontSize: 23, bold: true, color: C.white, verticalAlignment: "middle" });
  callout(slide, 176, 552, 901, 77, "Current action", "Early stopping disabled. COMPLETE the schedule or ABSTAIN.", C.red);
  footer(slide, "Exact one-sided 95% unsafe-stop upper bound = 0.9830476");
  note(slide,
    "There were only three candidate validation stops and two were unsafe. The exact upper bound is 98.3 percent. Fifty-nine zero-failure stops would be required under the frozen gate.",
    ["Local stopping evidence: artifacts/act/canonical/core_evidence.json", "Local release manifest: artifacts/act/release_readiness/RELEASE_MANIFEST.json"],
  );
}

// 15 — reproduction
{
  const slide = baseSlide("Everything in the defense is local and reproducible", "Appendix · reproduction", 15);
  const cmds = [
    ["Launch replay", "uv run python defense_2026_10_30/LIVE_DEMO/run_demo.py"],
    ["Rebuild replay data", "uv run python defense_2026_10_30/LIVE_DEMO/build_demo_data.py"],
    ["Verify package", "uv run python defense_2026_10_30/verify_package.py"],
  ];
  cmds.forEach(([h, c], i) => {
    const y = 178 + i * 129;
    text(slide, h, { left: 68, top: y, width: 250, height: 32 }, { fontSize: 16, bold: true, color: i === 2 ? C.green : C.cyan });
    shape(slide, "roundRect", { left: 68, top: y + 39, width: 1146, height: 62 }, C.ink2, { fill: C.line, width: 1 });
    text(slide, c, { left: 91, top: y + 52, width: 1100, height: 36 }, { fontSize: 15, color: C.white, typeface: "Arial" });
  });
  callout(slide, 68, 589, 1146, 70, "Integrity", "The verifier checks deterministic case selection, headline metrics, source hashes, required files, and canonical release hashes.", C.amber);
  footer(slide, "No public deployment or submitted artifact was modified");
  note(slide,
    "The package runs locally and includes a verifier. The canonical report, original deck, submitted Q&A, app, and core evidence remain hash-identical to the release manifest.",
    ["Local package: defense_2026_10_30/", "Local integrity record: defense_2026_10_30/INTEGRITY_REPORT.md"],
  );
}

for (let i = 0; i < deck.slides.items.length; i += 1) {
  const png = await deck.export({ slide: deck.slides.items[i], format: "png", scale: 1 });
  await fs.writeFile(path.join(buildDir, `slide-${String(i + 1).padStart(2, "0")}.png`), new Uint8Array(await png.arrayBuffer()));
}
const montage = await deck.export({ format: "webp", montage: true });
await fs.writeFile(path.join(buildDir, "deck-montage.webp"), new Uint8Array(await montage.arrayBuffer()));

const requirements = {
  explicitTotalSlideCount: 15,
  requiredNativeTableOwnerSlides: [],
  requiredNativeChartOwnerSlides: [5, 13],
  materializeLiteralChartWorkbooks: true,
};
const fontPolicy = { basis: "design", families: [FONT] };
const candidatePath = path.join(buildDir, "candidate.pptx");
await (await PresentationFile.exportPptx(deck)).save(candidatePath);
await finalizePresentation({
  ...requirements,
  workspaceDir,
  candidatePath,
  finalPath,
  pythonExecutable,
  integrityValidatorPath: path.join(skillDir, "container_tools/inspect_presentation_package_integrity.py"),
  layoutValidatorPath: path.join(skillDir, "container_tools/inspect_presentation_layout_geometry.py"),
  layoutArgs: ["--expected-slide-size-emu", "12192000,6858000", "--validate-bullet-geometry", "--validate-heading-fit"],
  fontPolicy,
  verifyArtifactToolImport: true,
  receiptPath: path.join(workspaceDir, ".codex-finalizer", "GATES_ACT_FINAL_DEFENSE_DECK.validation.json"),
});

console.log(finalPath);
