const state = { data: null, caseIndex: 0, round: 2, revealed: false, timer: null };
const $ = id => document.getElementById(id);
const pct = value => `${(Number(value) * 100).toFixed(value === 0 || value === 1 ? 0 : 1)}%`;
const num = value => Number(value).toFixed(3);

function trace(caseData, policy, round) {
  return caseData.traces.find(row => row.policy === policy && Number(row.round) === round);
}

function indices(value) {
  return new Set(String(value).split(";").filter(Boolean).map(Number));
}

function addedNow(caseData, current) {
  const now = indices(current.selected_indices);
  if (Number(current.round) === 1) return now;
  const prior = indices(trace(caseData, current.policy, Number(current.round) - 1).selected_indices);
  return new Set([...now].filter(item => !prior.has(item)));
}

function renderHeatmap(caseData, row) {
  const grid = $("heatmap");
  const n = Number(caseData.n_doses);
  const observed = indices(row.selected_indices);
  const latest = addedNow(caseData, row);
  grid.style.gridTemplateColumns = `82px repeat(${caseData.times.length}, 1fr)`;
  grid.innerHTML = `<div></div>${caseData.times.map(day => `<div class="axis">DIV ${day}</div>`).join("")}`;
  for (let dose = n - 1; dose >= 0; dose -= 1) {
    grid.insertAdjacentHTML("beforeend", `<div class="axis">Dose ${dose + 1}</div>`);
    caseData.times.forEach((_, time) => {
      const index = dose + time * n;
      const future = time + 1 > state.round;
      const classes = ["cell"];
      if (observed.has(index)) classes.push("observed");
      if (latest.has(index)) classes.push("new");
      if (future) classes.push("future");
      grid.insertAdjacentHTML("beforeend", `<div class="${classes.join(" ")}" title="Cell ${index}">${observed.has(index) ? "MEASURED" : "HIDDEN"}</div>`);
    });
  }
}

function render() {
  const caseData = state.data.cases[state.caseIndex];
  const cmv = trace(caseData, "max_variance", state.round);
  const fixed = trace(caseData, "fixed_sentinel", state.round);
  $("round").value = state.round;
  $("round-label").value = state.round;
  $("case-label").textContent = caseData.label.toUpperCase();
  $("compound").textContent = caseData.compound;
  $("selection-rule").textContent = caseData.selection_rule;
  $("cmv-recall").textContent = pct(cmv.effect_recall);
  $("cmv-precision").textContent = pct(cmv.effect_precision);
  $("cmv-nrmse").textContent = num(cmv.nrmse);
  $("cmv-uncertainty").textContent = num(cmv.uncertainty);
  $("fixed-recall").textContent = pct(fixed.effect_recall);
  $("fixed-nrmse").textContent = num(fixed.nrmse);
  const latest = [...addedNow(caseData, cmv)].sort((a,b) => a-b);
  $("next-step").innerHTML = `<strong>Round ${state.round} measurement:</strong> cells ${latest.join(", ")}. The selector chose the treated cells with the largest conditional posterior variance after the required vehicle observation.`;
  renderHeatmap(caseData, cmv);

  const scenario = $("scenario-state");
  const reveal = $("reveal");
  reveal.hidden = caseData.id !== "failure";
  if (caseData.id === "failure") {
    const decision = caseData.candidate_decision;
    const reached = state.round >= Number(decision.decision_round);
    scenario.className = `scenario-state${reached ? " danger" : ""}`;
    if (!reached) scenario.textContent = "Candidate action: CONTINUE";
    else if (!state.revealed) scenario.textContent = `Candidate STOP at DIV ${decision.decision_div} · release gate rejects automation`;
    else scenario.textContent = `RETAINED FAILURE · terminal NRMSE ${num(decision.terminal_nrmse)} · early stopping remains disabled`;
  } else {
    scenario.className = "scenario-state";
    const gain = Number(cmv.effect_recall) - Number(fixed.effect_recall);
    scenario.textContent = `CMV recall difference at this round: ${gain >= 0 ? "+" : ""}${pct(gain)}`;
  }
}

async function boot() {
  const response = await fetch("data.json", { cache: "no-store" });
  if (!response.ok) throw new Error(`data.json returned ${response.status}`);
  state.data = await response.json();
  state.data.cases.forEach((item, index) => $("case-select").add(new Option(item.label, index)));
  $("case-select").addEventListener("change", event => { state.caseIndex = Number(event.target.value); state.round = 2; state.revealed = false; render(); });
  $("round").addEventListener("input", event => { state.round = Number(event.target.value); render(); });
  $("reveal").addEventListener("click", () => { state.revealed = !state.revealed; $("reveal").textContent = state.revealed ? "Hide retained failure" : "Reveal retained failure"; render(); });
  $("play").addEventListener("click", () => {
    clearInterval(state.timer); state.round = 1; render();
    state.timer = setInterval(() => { if (state.round >= 4) return clearInterval(state.timer); state.round += 1; render(); }, 1050);
  });
  $("audit").addEventListener("click", () => { const node = $("hashes"); node.hidden = !node.hidden; node.textContent = JSON.stringify(state.data.sources, null, 2); });
  render();
}

boot().catch(error => {
  document.body.innerHTML = `<main><h1>Replay failed to load</h1><pre>${error.message}</pre><p>Run <code>python defense_2026_10_30/LIVE_DEMO/run_demo.py</code> from the repository.</p></main>`;
});
