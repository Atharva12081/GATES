# ruff: noqa: E501
from __future__ import annotations

import json

try:
    from .demo_data import CASE_ORDER, EvidenceBundle, select_case
    from .demo_logic import case_story, decision_state, endpoint_label
except ImportError:  # Streamlit executes this module with app/ on sys.path.
    from demo_data import CASE_ORDER, EvidenceBundle, select_case
    from demo_logic import case_story, decision_state, endpoint_label


def build_terminal_payload(evidence: EvidenceBundle) -> dict:
    case_ids = ("success", "refusal", "failure")
    payload_cases = []
    for case_id, selection_rule in zip(case_ids, CASE_ORDER, strict=True):
        case, trajectory, decision = select_case(evidence, selection_rule)
        frames = []
        for _, current in trajectory.iterrows():
            current_time = float(current["decision_time"])
            state = decision_state(selection_rule, current_time, current, decision)
            frames.append(
                {
                    "time": current_time,
                    "probability": float(current["probability"]),
                    "confidence": state.confidence,
                    "observations": int(current["observations_available"]),
                    "prediction": state.prediction,
                    "familiarityScore": state.familiarity_score,
                    "familiarityThreshold": state.familiarity_threshold,
                    "familiarityStatus": state.familiarity_status,
                    "action": state.action,
                    "savedFraction": state.observations_saved,
                }
            )
        payload_cases.append(
            {
                "id": case_id,
                "selectionRule": selection_rule,
                "unitId": str(case["unit_id"]),
                "experiment": str(decision["group_id"]),
                "fold": int(decision["fold"]),
                "terminalTime": float(decision["terminal_time"]),
                "decision": str(decision["decision"]),
                "prediction": endpoint_label(decision["prediction"]),
                "groundTruth": endpoint_label(decision["endpoint"]),
                "savedFraction": float(decision["saved_fraction"]),
                "story": case_story(selection_rule),
                "frames": frames,
            }
        )

    headline = evidence.summary["headline"]
    return {
        "headline": {
            "eesr": float(headline["eesr"]),
            "coverage": float(headline["coverage"]),
            "savings": float(headline["observation_savings"]),
            "units": int(headline["test_units"]),
            "experiments": int(evidence.decisions["group_id"].nunique()),
        },
        "release": {
            "id": evidence.manifest["freeze_name"],
            "commit": evidence.manifest["evidence_commit"],
            "datasetSha256": evidence.manifest["dataset_sha256"],
            "source": (
                f"Zenodo {evidence.source_record['record_id']} · {evidence.source_record['file']}"
            ),
        },
        "cases": payload_cases,
    }


def build_terminal_html(evidence: EvidenceBundle) -> str:
    payload = json.dumps(build_terminal_payload(evidence), separators=(",", ":")).replace(
        "</", "<\\/"
    )
    return TERMINAL_HTML.replace("__GATES_PAYLOAD__", payload)


TERMINAL_HTML = r"""

<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>GATES // Frozen Evidence Terminal</title>
<style>
:root{--bg:#05080b;--panel:#080d12;--panel2:#0b1117;--line:#1c2a34;--line2:#263845;--text:#c9d5dd;--muted:#637583;--cyan:#5c9bc4;--green:#49a879;--amber:#d0a03b;--red:#c45f62;--white:#eef4f7}
*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;overflow:hidden;background:var(--bg);color:var(--text);font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,"Liberation Mono",monospace;font-variant-numeric:tabular-nums}
button{font:inherit}button:focus-visible{outline:1px solid var(--cyan);outline-offset:2px}
.terminal{height:100vh;min-height:720px;display:grid;grid-template-rows:64px 28px 44px 1fr 150px 24px;background:var(--bg)}
.topbar{display:grid;grid-template-columns:370px 1fr 500px;border-bottom:1px solid var(--line);background:#060a0e}
.brand{display:flex;align-items:center;padding:0 14px;border-right:1px solid var(--line);gap:11px}.brand-mark{color:var(--cyan);font-weight:900;font-size:21px;letter-spacing:-1px}.brand-copy{font-size:9px;line-height:1.3;color:var(--muted);letter-spacing:.09em}.brand-copy strong,.brand-copy span{display:block;white-space:nowrap}.brand-copy strong{color:var(--text);font-size:10px}
.system-strip{display:flex;align-items:center;gap:17px;padding:0 13px;font-size:9px;color:var(--muted);white-space:nowrap}.sys-live{color:var(--green)}.sys-live:before{content:"";display:inline-block;width:6px;height:6px;background:var(--green);margin-right:6px;animation:blink 1.6s steps(1) infinite}
.headlines{height:64px;min-height:64px;overflow:hidden;display:grid;grid-template-columns:repeat(3,1fr);border-left:1px solid var(--line)}.headline{height:64px;min-height:64px;display:grid;align-content:center;padding:0 12px;border-right:1px solid var(--line)}.headline label{display:block;color:var(--muted);font-size:8px;letter-spacing:.08em}.headline strong{display:block;color:var(--white);font-size:17px;line-height:1.15}.headline small{display:block;font-size:7px;line-height:1.1;color:#50606b;margin-top:3px}
.tape{overflow:hidden;border-bottom:1px solid var(--line);background:#070b0f;color:#7890a0;font-size:9px;line-height:25px;white-space:nowrap}.tape-track{display:inline-block;min-width:200%;animation:tape 34s linear infinite}.tick{margin-right:28px}.tick b{font-weight:600;color:#aec0cc}.tick .up{color:var(--green)}.tick .warn{color:var(--amber)}.tick .down{color:var(--red)}
@keyframes tape{from{transform:translateX(0)}to{transform:translateX(-50%)}}@keyframes blink{50%{opacity:.35}}
.nav{height:42px;min-height:42px;display:grid;grid-template-columns:315px 1fr 430px;border-bottom:1px solid var(--line);background:#060a0e}.case-tabs,.transport,.timeline{height:41px;min-height:41px}.case-tabs{display:flex;border-right:1px solid var(--line)}.case-tab{height:41px;flex:1;border:0;border-right:1px solid var(--line);background:#070b0f;color:#61727f;font-size:9px;letter-spacing:.05em;cursor:pointer}.case-tab.active{background:#0c141b;color:var(--white);box-shadow:inset 0 -2px var(--cyan)}.case-tab[data-case="failure"].active{box-shadow:inset 0 -2px var(--red)}
.transport{display:flex;align-items:center;padding:5px 8px;gap:6px}.transport button,.audit-toggle{height:30px;border:1px solid var(--line2);background:#0a1016;color:#91a2ad;font-size:9px;letter-spacing:.04em;padding:0 12px;cursor:pointer}.transport button:hover,.audit-toggle:hover{border-color:#46647a;color:var(--white)}.transport .primary{color:#b9d8ec;border-color:#3d6078}.transport button:disabled{opacity:.35;cursor:default}.run-state{margin-left:auto;color:var(--muted);font-size:8px}.run-state.live{color:var(--cyan)}
.timeline{position:relative;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));align-items:stretch;padding:0 18px;border-left:1px solid var(--line)}.timeline:before{content:"";position:absolute;left:calc(18px + (100% - 36px)/12);right:calc(18px + (100% - 36px)/12);top:15px;height:1px;background:#263944}.time-node{position:relative;z-index:1;min-width:0;height:41px;padding:24px 0 0;border:0;background:transparent;color:#455661;font-size:8px;line-height:12px;text-align:center;cursor:pointer}.time-node:after{content:"";position:absolute;top:12px;left:calc(50% - 3px);width:6px;height:6px;background:#24343f;border:1px solid #344954}.time-node.past{color:#708797}.time-node.past:after{background:#44677f}.time-node.current{color:#b9dbef}.time-node.current:after{width:10px;height:10px;top:10px;left:calc(50% - 5px);background:var(--cyan);border-color:#9bc7df;animation:nodeflash .6s ease-out}.time-node.terminal:after{background:var(--state);border-color:var(--state)}@keyframes nodeflash{0%{transform:scale(.45)}65%{transform:scale(1.4)}100%{transform:scale(1)}}
.workspace{position:relative;display:grid;grid-template-columns:minmax(0,1.75fr) minmax(350px,.78fr);min-height:0}.chart-panel{position:relative;min-width:0;border-right:1px solid var(--line);background:#060a0e}.panel-head{height:34px;display:flex;align-items:center;padding:0 12px;border-bottom:1px solid var(--line);font-size:9px;color:var(--muted);letter-spacing:.06em}.panel-head strong{color:var(--text);font-weight:600}.panel-head .right{margin-left:auto}.chart-wrap{position:absolute;inset:35px 0 0}.chart-wrap canvas{width:100%;height:100%;display:block}.chart-legend{position:absolute;left:58px;top:44px;display:flex;gap:18px;font-size:8px;color:var(--muted);pointer-events:none}.legend-line:before{content:"";display:inline-block;width:17px;height:2px;background:var(--cyan);margin:0 5px 2px 0}.legend-bound:before{content:"";display:inline-block;width:17px;border-top:1px dashed #46545d;margin:0 5px 2px 0}
.decision-panel{display:grid;grid-template-rows:34px 1fr;background:#080d12;min-width:0}.decision-body{position:relative;min-height:0;padding:13px 15px;overflow:hidden;display:flex;flex-direction:column}.decision-label{font-size:8px;color:var(--muted);letter-spacing:.14em}.decision-state{font-size:48px;line-height:1.03;font-weight:900;letter-spacing:-2px;color:var(--state);margin:8px 0 4px}.decision-explain{font-size:10px;line-height:1.45;color:#94a6b1;min-height:30px}.decision-grid{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line);border-left:1px solid var(--line);margin-top:12px}.datum{min-height:67px;padding:8px 9px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);background:#070c10}.datum label{display:block;font-size:7px;color:var(--muted);letter-spacing:.09em}.datum strong{display:block;font-size:18px;color:var(--white);margin-top:5px}.datum small{display:block;font-size:7px;color:#52636e;margin-top:2px}.datum.flash{animation:valueflash .62s ease-out}.datum.attention strong{color:var(--amber)}@keyframes valueflash{0%{background:#13202a;color:#fff}100%{background:#070c10}}
.decision-live{flex:1;min-height:0;margin-top:10px;display:grid;grid-template-rows:auto 1fr;border:1px solid var(--line);background:#060b0f}.delta-strip{display:grid;grid-template-columns:repeat(3,1fr);border-bottom:1px solid var(--line)}.delta-cell{padding:8px 9px;border-right:1px solid var(--line)}.delta-cell:last-child{border-right:0}.delta-cell label{display:block;font-size:7px;color:var(--muted);letter-spacing:.08em}.delta-cell strong{display:block;margin-top:4px;font-size:14px;color:var(--white)}.delta-cell strong.changed{animation:textflash .65s ease-out}.ledger{min-height:0;padding:8px 9px;display:grid;grid-template-rows:auto 1fr}.ledger-head{display:flex;justify-content:space-between;font-size:7px;color:var(--muted);letter-spacing:.1em;margin-bottom:5px}#ledger-rows{min-height:0;display:grid;grid-template-rows:repeat(6,minmax(18px,1fr))}.ledger-row{min-height:18px;display:grid;grid-template-columns:38px 1fr 1fr 68px;align-items:center;border-top:1px solid #111c23;font-size:8px;color:#53636e}.ledger-row.seen{color:#91a4b1}.ledger-row.current{color:var(--white);background:#0b141a}.ledger-row b{font-weight:600;color:inherit;text-align:right}.ledger-row .ledger-action{color:var(--muted)}.ledger-row.current .ledger-action{color:var(--state)}
.state-note{margin-top:10px;padding:7px 8px;border-left:2px solid var(--state);background:#090f14;font-size:8px;color:#8295a1}.audit-error{display:none;margin-top:8px;padding:7px;border:1px solid #733d40;color:#df8b8e;background:#130b0d;font-size:9px}.audit-error.visible{display:block;animation:valueflash .7s ease-out}.eval-overlay{position:absolute;inset:0;background:#080d12;z-index:5;display:none;align-content:center;padding:24px}.eval-overlay.visible{display:grid;animation:evalout .72s ease-in-out forwards}.eval-kicker{font-size:8px;color:var(--cyan);letter-spacing:.15em}.eval-main{font-size:19px;color:var(--white);margin-top:8px}.eval-gates{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:18px}.eval-gate{border-top:2px solid #3d5c70;padding-top:6px}.eval-gate label{display:block;font-size:7px;color:var(--muted)}.eval-gate strong{display:block;font-size:11px;margin-top:4px}@keyframes evalout{0%,62%{opacity:1}100%{opacity:0;visibility:hidden}}
.telemetry{display:grid;grid-template-columns:1.2fr 1fr 1fr 1fr;border-top:1px solid var(--line);background:#060a0e}.telemetry>section{border-right:1px solid var(--line);padding:9px 11px;min-width:0}.telemetry h3{font-size:8px;color:var(--muted);font-weight:500;letter-spacing:.12em;margin:0 0 8px}.micro-row{display:flex;align-items:baseline;justify-content:space-between;border-bottom:1px solid #111c23;padding:3px 0;font-size:8px;color:#61727d}.micro-row b{font-size:11px;color:#b8c7d0;font-weight:600}.micro-row .ok{color:var(--green)}.micro-row .warn{color:var(--amber)}.micro-row .bad{color:var(--red)}.bar{height:3px;background:#17242d;margin-top:8px;overflow:hidden}.bar i{display:block;height:100%;background:var(--cyan);transition:width .45s ease}.story{font-size:9px;line-height:1.45;color:#8295a1}.story b{display:block;color:#c0ced7;margin-bottom:5px}.audit-grid{display:grid;grid-template-columns:1fr 1fr;gap:4px 12px;font-size:7px}.audit-grid span{color:#53636e}.audit-grid b{color:#9dabb4;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.footer{display:flex;align-items:center;padding:0 12px;border-top:1px solid var(--line);background:#05080b;color:#45545e;font-size:7px;letter-spacing:.05em}.footer .right{margin-left:auto}.status-light{display:inline-block;width:5px;height:5px;background:var(--green);margin-right:5px}
.summary{position:absolute;inset:0;z-index:20;background:#060a0e;display:none;align-content:center;padding:48px}.summary.visible{display:grid}.summary h1{font-size:35px;margin:0 0 25px}.summary-grid{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--line);border-left:1px solid var(--line)}.summary-item{padding:22px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);font-size:9px;color:var(--muted)}.summary-item b{display:block;font-size:22px;color:var(--c);margin-bottom:7px}.summary button{margin-top:18px;width:150px;height:32px;background:#0a1117;color:var(--text);border:1px solid var(--line2);cursor:pointer}
.terminal.audit-open{grid-template-rows:64px 28px 44px 1fr 176px 24px}.terminal.audit-open .telemetry{grid-template-columns:1fr 1fr 1fr 1.45fr}
@media(prefers-reduced-motion:reduce){*{animation-duration:.001ms!important;animation-iteration-count:1!important;transition-duration:.001ms!important}.tape-track{animation:none}}
@media(max-width:1050px){.topbar{grid-template-columns:280px 1fr 390px}.workspace{grid-template-columns:1.45fr 390px}.terminal{min-width:950px}}

/* ═══════════════════════════════════════════════════════
   GATES AESTHETIC OVERRIDES — Neon + Readable
   ═══════════════════════════════════════════════════════ */

/* — Neon palette — */
:root {
  --cyan: #00e5ff;
  --green: #00ffaa;
  --amber: #ffcc00;
  --red: #ff3b6a;
  --white: #f0f6fa;
  --text: #d4dfe7;
  --muted: #9aadb9;
}

/* — Global font-size bump — */
html, body { font-size: 14px; }

/* — Brand bar — */
.brand-mark  { font-size: 28px !important; text-shadow: 0 0 14px var(--cyan); }
.brand-copy  { font-size: 12px !important; line-height: 1.35 !important; }
.brand-copy strong { font-size: 13px !important; }

/* — System strip — */
.system-strip { font-size: 12px !important; font-weight: 600; }

/* — Headlines (EESR / Coverage / Savings) — */
.headline label { font-size: 11px !important; }
.headline strong { font-size: 25px !important; text-shadow: 0 0 10px rgba(255,255,255,0.35); }
.headline small  { font-size: 11px !important; color: #8ca0ad !important; }

/* — Ticker tape — */
.tape         { font-size: 12px !important; font-weight: 600; line-height: 28px !important; border-bottom-color: var(--cyan) !important; box-shadow: inset 0 0 12px rgba(0,229,255,0.12); }
.tick b       { color: #c8dae6; }

/* — Nav / case tabs — */
.case-tab     { font-size: 13px !important; font-weight: 700; letter-spacing: .06em; }
.case-tab.active { color: var(--white) !important; }

/* — Transport buttons — */
.transport button, .audit-toggle { font-size: 12px !important; font-weight: 700; padding: 0 13px !important; }
.run-state    { font-size: 11px !important; font-weight: 700; }

/* — Timeline nodes — */
.time-node    { font-size: 12px !important; font-weight: 700; }
.time-node.current { color: var(--white) !important; }
.time-node.current:after {
  background: var(--cyan) !important;
  box-shadow: 0 0 12px 3px var(--cyan) !important;
  animation: nodeflash 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
}

/* — Panel headers — */
.panel-head       { font-size: 13px !important; }
.panel-head strong { font-size: 13px !important; }
.panel-head .right { font-size: 12px !important; }

/* — Chart legend — */
.chart-legend { font-size: 12px !important; font-weight: 600; }

/* — Decision panel — */
.decision-label   { font-size: 11px !important; }
.decision-state   { font-size: 60px !important; text-shadow: 0 0 20px var(--state); }
.decision-explain { font-size: 13px !important; font-weight: 600; color: #b8cbd6 !important; }

/* — Datum cards (RPE+ / Confidence / Familiarity / Saved) — */
.datum label  { font-size: 10px !important; }
.datum strong { font-size: 25px !important; text-shadow: 0 0 8px rgba(255,255,255,0.4); }
.datum small  { font-size: 11px !important; color: #8195a2 !important; }

/* — State note — */
.state-note   { font-size: 11px !important; font-weight: 600; }

/* — Audit error — */
.audit-error  { font-size: 12px !important; font-weight: 700; }

/* — Eval overlay — */
.eval-kicker      { font-size: 11px !important; }
.eval-main        { font-size: 24px !important; }
.eval-gate label  { font-size: 10px !important; }
.eval-gate strong { font-size: 16px !important; }

/* — Telemetry strip — */
.telemetry h3     { font-size: 12px !important; }
.micro-row        { font-size: 12px !important; padding: 4px 0 !important; }
.micro-row b      { font-size: 15px !important; }
.story            { font-size: 12px !important; line-height: 1.5 !important; }
.story b          { font-size: 13px !important; }
.audit-grid       { font-size: 11px !important; gap: 5px 14px !important; }
.audit-grid b     { font-size: 12px !important; }

/* — Footer — */
.footer { font-size: 11px !important; font-weight: 600; }

/* — Summary overlay — */
.summary h1       { font-size: 42px !important; text-shadow: 0 0 18px var(--cyan); }
.summary-item     { font-size: 12px !important; }
.summary-item b   { font-size: 28px !important; }
.summary button   { font-size: 12px !important; }

/* — Better value-flash animation — */
@keyframes valueflash {
  0%   { background: rgba(0,229,255,0.25); color: #fff; text-shadow: 0 0 10px #fff; }
  100% { background: #070c10; }
}

/* — Subtle panel glow borders — */
.topbar, .nav { border-bottom-color: rgba(0,229,255,0.25) !important; }
.chart-panel  { border-right-color: rgba(0,229,255,0.15) !important; }
.telemetry    { border-top-color: rgba(0,229,255,0.2)  !important; }

/* — Precision layout corrections — */
.topbar { min-height: 64px; }
.headline { padding: 0 14px !important; }
.headline label, .headline strong, .headline small { margin-left: 0; }
.headline small { line-height: 1.1 !important; margin-top: 3px !important; }
.system-strip { gap: 14px !important; overflow: hidden; }
.runtime-stat { color: #77909f; }
.runtime-stat b { color: #d7e5ed; font-weight: 700; }
.runtime-stat.pulse b { animation: textflash .55s ease-out; }
@keyframes textflash { 0% { color: #fff; text-shadow: 0 0 12px var(--cyan); } 100% { color: inherit; text-shadow: none; } }
.decision-live { color: #91a4b1; }
.delta-cell label, .ledger-head { font-size: 11px !important; }
.delta-cell strong { font-size: 18px !important; }
.ledger-row { font-size: 12px !important; font-weight: 600; }
.audit-grid { grid-template-columns: minmax(90px,.7fr) minmax(0,1.8fr) !important; font-size: 11px !important; gap: 5px 14px !important; }
.audit-grid span { color: #718491 !important; }
.audit-grid b { font-size: 12px !important; color: #d0dbe2 !important; }
.telemetry h3 { font-size: 12px !important; color: #91a7b5 !important; }
@media(max-width:1200px){
  .terminal{min-width:900px !important}
  .topbar{grid-template-columns:300px minmax(210px,1fr) 390px !important}
  .nav{grid-template-columns:225px minmax(420px,1fr) 255px !important}
  #rt-age{display:none}
  #clock{display:none}
  #rt-fps{display:none}
  .system-strip{gap:11px !important;padding:0 10px !important}
  .brand{padding:0 10px !important;gap:8px !important}
  .brand-mark{font-size:24px !important}
  .brand-copy{font-size:11px !important}
  .brand-copy strong{font-size:11px !important}
  .transport button,.audit-toggle{padding:0 9px !important;font-size:11px !important}
  .run-state{display:none}
  .timeline{padding:0 9px !important}
  .timeline:before{left:calc(9px + (100% - 18px)/12);right:calc(9px + (100% - 18px)/12)}
}

</style>
</head>
<body>
<main class="terminal" id="terminal">
  <header class="topbar">
    <div class="brand"><div class="brand-mark">GATES</div><div class="brand-copy"><strong>GROUP-AWARE / TIME-EFFICIENT</strong><span>FROZEN EVIDENCE TERMINAL</span></div></div>
    <div class="system-strip"><span class="sys-live">SYSTEM LIVE</span><span id="clock">--:--:-- IST</span><span class="runtime-stat" id="rt-frame">FRAME <b>01/06</b></span><span class="runtime-stat" id="rt-fps">RENDER <b>-- FPS</b></span><span class="runtime-stat" id="rt-age">PREFIX AGE <b>0.0 s</b></span></div>
    <div class="headlines"><div class="headline"><label>OBSERVED EESR</label><strong id="h-eesr">--</strong><small>HELD-OUT</small></div><div class="headline"><label>EARLY COVERAGE</label><strong id="h-cov">--</strong><small>HELD-OUT</small></div><div class="headline"><label>OBS SAVINGS</label><strong id="h-sav">--</strong><small>RETROSPECTIVE</small></div></div>
  </header>
  <div class="tape"><div class="tape-track" id="tape"></div></div>
  <nav class="nav"><div class="case-tabs" id="case-tabs"></div><div class="transport"><button type="button" class="primary" id="play" onclick="playCase(state.caseIndex,false)">▶ PLAY CASE</button><button type="button" id="showcase" onclick="playCase(0,true)">▶ FULL SHOWCASE</button><button type="button" id="pause" onclick="cancel()" disabled>Ⅱ PAUSE</button><button type="button" id="reset" onclick="cancel();selectCase(0,false)">↺ RESET</button><button type="button" id="reveal" onclick="cancel();revealFailure()" hidden>REVEAL ENDPOINT</button><button type="button" class="audit-toggle" id="audit" onclick="toggleAudit()">AUDIT</button><span class="run-state" id="run-state">READY</span></div><div class="timeline" id="timeline"></div></nav>
  <section class="workspace" id="workspace">
    <div class="chart-panel"><div class="panel-head"><strong>FROZEN PREFIX / P(RPE+)</strong><span class="right" id="chart-meta"></span></div><div class="chart-legend"><span class="legend-line">OBSERVED PREDICTION</span><span class="legend-bound">CLASS BOUNDARY</span><span>SHADED / UNOBSERVED</span></div><div class="chart-wrap"><canvas id="chart"></canvas></div></div>
    <aside class="decision-panel"><div class="panel-head"><strong>GATES DECISION ENGINE</strong><span class="right" id="decision-time"></span></div><div class="decision-body" id="decision-body"><div class="eval-overlay" id="eval"><div class="eval-kicker" id="eval-kicker">NEW OBSERVATION</div><div class="eval-main" id="eval-main">EVALUATING FROZEN RULE…</div><div class="eval-gates"><div class="eval-gate"><label>PREDICTION</label><strong id="eg-pred">—</strong></div><div class="eval-gate"><label>CONFIDENCE</label><strong id="eg-conf">—</strong></div><div class="eval-gate"><label>FAMILIARITY</label><strong id="eg-fam">—</strong></div></div></div><div class="decision-label">CURRENT TERMINAL STATE</div><div class="decision-state" id="decision">—</div><div class="decision-explain" id="explain">—</div><div class="decision-grid"><div class="datum" id="d-pred"><label>ENDPOINT CALL</label><strong id="prediction">—</strong><small id="probability">—</small></div><div class="datum" id="d-conf"><label>PREDICTIVE CONFIDENCE</label><strong id="confidence">—</strong><small>FROZEN CALIBRATED OUTPUT</small></div><div class="datum" id="d-fam"><label>FAMILIARITY / REFUSAL</label><strong id="familiarity">—</strong><small id="fam-detail">—</small></div><div class="datum" id="d-save"><label>OBSERVATIONS SAVED</label><strong id="saved">—</strong><small id="saved-detail">—</small></div></div><div class="state-note" id="state-note">—</div><div class="audit-error" id="audit-error">GROUND TRUTH REVEALED / ERRONEOUS EARLY STOP / RETAINED IN FROZEN EVALUATION</div><div class="decision-live"><div class="delta-strip"><div class="delta-cell"><label>Δ P(RPE+) / PRIOR</label><strong id="delta-p">BASE</strong></div><div class="delta-cell"><label>Δ CONFIDENCE / PRIOR</label><strong id="delta-conf">BASE</strong></div><div class="delta-cell"><label>FAMILIARITY HEADROOM</label><strong id="fam-headroom">—</strong></div></div><div class="ledger"><div class="ledger-head"><span>FROZEN PREFIX LEDGER</span><span id="ledger-count">1 / 6 OBSERVED</span></div><div id="ledger-rows"></div></div></div></div></aside>
    <div class="summary" id="summary"><label>FROZEN HELD-OUT REPLAY COMPLETE</label><h1>GATES</h1><div class="summary-grid"><div class="summary-item" style="--c:var(--green)"><b>STOP</b>COMPLETE EVIDENCE RULE PASSES</div><div class="summary-item" style="--c:var(--amber)"><b>CONTINUE</b>MORE EVIDENCE REQUIRED</div><div class="summary-item" style="--c:var(--red)"><b>ABSTAIN</b>EARLY AUTOMATION DISABLED</div></div><button type="button" id="summary-reset" onclick="cancel();selectCase(0,false)">↺ RESET TERMINAL</button></div>
  </section>
  <section class="telemetry"><section><h3>LIVE EVIDENCE SNAPSHOT</h3><div class="micro-row"><span>EXPERIMENT</span><b id="exp">—</b></div><div class="micro-row"><span>UNIT</span><b id="unit">—</b></div><div class="micro-row"><span>OBS CONSUMED</span><b id="obs">—</b></div><div class="micro-row"><span>CANDIDATE TIME</span><b id="tval">—</b></div></section><section><h3>RULE TELEMETRY</h3><div class="micro-row"><span>P(RPE+)</span><b id="praw">—</b></div><div class="micro-row"><span>OOD SCORE</span><b id="ood">—</b></div><div class="micro-row"><span>OOD THRESHOLD</span><b id="threshold">—</b></div><div class="bar"><i id="oodbar"></i></div></section><section><h3>CASE NARRATIVE</h3><div class="story"><b id="case-name">—</b><span id="story">—</span></div></section><section><h3>FROZEN AUDIT RECORD</h3><div class="audit-grid"><span>RELEASE</span><b id="release">—</b><span>FOLD</span><b id="fold">—</b><span>TERMINAL</span><b id="terminal-time">—</b><span>GROUND TRUTH</span><b id="truth">HIDDEN</b><span>SOURCE</span><b id="source">—</b><span>COMMIT</span><b id="commit">—</b></div></section></section>
  <footer class="footer"><span><i class="status-light"></i>FROZEN EVIDENCE CONNECTED</span><span class="right">DISCRETE CANDIDATE TIMES / 12 h CADENCE / VISUAL TRANSITION ONLY / NO SYNTHETIC MEASUREMENTS</span></footer>
</main>
<script>

// Canvas Glow Overrides
const _ctx = CanvasRenderingContext2D.prototype;
const _stroke = _ctx.stroke;
_ctx.stroke = function() {
    if (this.strokeStyle === '#5c9bc4') {
        this.shadowColor = '#00e5ff';
        this.shadowBlur = 12;
        this.strokeStyle = '#00e5ff';
    }
    _stroke.apply(this, arguments);
    this.shadowBlur = 0;
};
const _fill = _ctx.fill;
_ctx.fill = function() {
    if (this.fillStyle === '#9bc9e5' || this.fillStyle === '#5c9bc4') {
        this.shadowColor = '#00e5ff';
        this.shadowBlur = 12;
        if (this.fillStyle === '#5c9bc4') this.fillStyle = '#00e5ff';
        if (this.fillStyle === '#9bc9e5') this.fillStyle = '#ffffff';
    }
    _fill.apply(this, arguments);
    this.shadowBlur = 0;
};

const DATA=__GATES_PAYLOAD__;
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=id=>document.getElementById(id);
const tones={CONTINUE:'#d0a03b',STOP:'#49a879',ABSTAIN:'#c45f62'};
const state={caseIndex:0,frameIndex:0,playing:false,token:0,revealed:false,audit:false,chartAnim:null,lastFrameAt:performance.now(),fps:0,fpsFrames:0,fpsWindow:performance.now(),runtimePaint:0};
const sleep=ms=>new Promise(r=>setTimeout(r,reduced?0:ms));
const pct=(v,d=1)=>(v*100).toFixed(d)+'%';
const currentCase=()=>DATA.cases[state.caseIndex]; const currentFrame=()=>currentCase().frames[state.frameIndex];

function init(){
  $('h-eesr').textContent=pct(DATA.headline.eesr,2);$('h-cov').textContent=pct(DATA.headline.coverage,2);$('h-sav').textContent=pct(DATA.headline.savings,2);
  $('release').textContent=DATA.release.id;$('source').textContent=DATA.release.source;$('commit').textContent=DATA.release.commit.slice(0,12);
  buildTape();buildCases();selectCase(0,false);tickClock();setInterval(tickClock,1000);requestAnimationFrame(runtimeLoop);
  addEventListener('resize',()=>drawChart(1));requestAnimationFrame(()=>drawChart(1));
}
function tickClock(){const now=new Date();$('clock').textContent=new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Kolkata',hour:'2-digit',minute:'2-digit',second:'2-digit',hour12:false}).format(now)+' IST'}
function runtimeLoop(now){state.fpsFrames++;if(now-state.fpsWindow>=500){state.fps=Math.round(state.fpsFrames*1000/(now-state.fpsWindow));state.fpsFrames=0;state.fpsWindow=now;$('rt-fps').innerHTML=`RENDER <b>${state.fps} FPS</b>`}if(now-state.runtimePaint>=100){$('rt-age').innerHTML=`PREFIX AGE <b>${((now-state.lastFrameAt)/1000).toFixed(1)} s</b>`;state.runtimePaint=now}requestAnimationFrame(runtimeLoop)}
function buildTape(){let parts=[];for(let pass=0;pass<2;pass++)for(const c of DATA.cases)for(const f of c.frames){const cls=f.action==='STOP'?'up':f.action==='ABSTAIN'?'down':'warn';parts.push(`<span class="tick">${c.experiment}/${f.time.toFixed(0)}h <b>${pct(f.probability,1)}</b> CONF <b>${pct(f.confidence,1)}</b> FAM <b>${f.familiarityScore.toFixed(2)}/${f.familiarityThreshold.toFixed(2)}</b> <b class="${cls}">${f.action}</b></span>`)}$('tape').innerHTML=parts.join('')}
function buildCases(){$('case-tabs').innerHTML=DATA.cases.map((c,i)=>`<button type="button" class="case-tab" data-case="${c.id}" data-index="${i}" onclick="cancel();selectCase(${i},true)">${c.id.toUpperCase()}</button>`).join('')}
function buildTimeline(){const c=currentCase();$('timeline').innerHTML=c.frames.map((f,i)=>{let cl=i<state.frameIndex?'past':i===state.frameIndex?'current':'';if(f.time===c.terminalTime&&i===state.frameIndex)cl+=' terminal';return `<button type="button" class="time-node ${cl}" style="--state:${tone()}" data-index="${i}" onclick="cancel();goFrame(${i},true)">${f.time.toFixed(0)}h</button>`}).join('')}
function tone(){if(currentCase().id==='failure'&&state.revealed)return '#c45f62';return tones[currentFrame().action]}
function cancel(){state.playing=false;state.token++;setRun('READY');$('play').disabled=false;$('showcase').disabled=false;$('pause').disabled=true}
function setRun(text){$('run-state').textContent=text;$('run-state').className='run-state'+(state.playing?' live':'')}
function selectCase(index,animate=true){state.caseIndex=index;state.frameIndex=0;state.revealed=false;$('summary').classList.remove('visible');document.querySelectorAll('.case-tab').forEach((b,i)=>b.classList.toggle('active',i===index));goFrame(0,animate)}
function flash(id,attention=false){const el=$(id);el.classList.remove('flash','attention');void el.offsetWidth;el.classList.add('flash');if(attention)el.classList.add('attention')}
function evaluate(frame,reveal=false){const ev=$('eval');$('eg-pred').textContent=frame.prediction;$('eg-conf').textContent=pct(frame.confidence);$('eg-fam').textContent=frame.familiarityStatus;$('eval-kicker').textContent=reveal?'GROUND TRUTH REVEALED':'NEW OBSERVATION / '+frame.time.toFixed(0)+' h';$('eval-main').textContent=reveal?'COMPARING ENDPOINT WITH FROZEN CALL…':'EVALUATING FROZEN RULE…';ev.classList.remove('visible');void ev.offsetWidth;ev.classList.add('visible')}
function goFrame(index,animate=true){const c=currentCase(),prev=state.frameIndex;state.frameIndex=Math.max(0,Math.min(index,c.frames.length-1));state.lastFrameAt=performance.now();const f=currentFrame();state.revealed=state.revealed&&c.id==='failure';buildTimeline();$('chart-meta').textContent=`${c.experiment} / ${f.time.toFixed(0)} h / ${f.observations} OBS`;$('decision-time').textContent=`T=${f.time.toFixed(0)} h`;$('exp').textContent=c.experiment;$('unit').textContent=c.unitId;$('obs').textContent=f.observations;$('tval').textContent=f.time.toFixed(0)+' h';$('case-name').textContent=c.selectionRule.toUpperCase();$('story').textContent=c.story;$('fold').textContent=c.fold;$('terminal-time').textContent=c.terminalTime.toFixed(0)+' h';updateValues(f,c);updatePrefixTelemetry(c,f);if(animate)evaluate(f,false);animateChart(prev,state.frameIndex);$('audit-error').classList.toggle('visible',c.id==='failure'&&state.revealed)}
function updateValues(f,c){const action=f.action,err=c.id==='failure'&&state.revealed;const color=err?'#c45f62':tones[action];document.documentElement.style.setProperty('--state',color);$('decision').textContent=action;$('decision').style.color=color;$('prediction').textContent=f.prediction;$('probability').textContent='P(RPE+) '+pct(f.probability);$('confidence').textContent=pct(f.confidence);$('familiarity').textContent=f.familiarityStatus;$('fam-detail').textContent=f.familiarityScore.toFixed(2)+' / LIMIT '+f.familiarityThreshold.toFixed(2);$('saved').textContent=f.savedFraction==null?'PENDING':pct(f.savedFraction);$('saved-detail').textContent=f.savedFraction==null?'NO EARLY DECISION':`DECISION ${c.terminalTime.toFixed(0)} h`;$('praw').textContent=f.probability.toFixed(6);$('ood').textContent=f.familiarityScore.toFixed(6);$('threshold').textContent=f.familiarityThreshold.toFixed(6);$('oodbar').style.width=Math.min(f.familiarityScore/f.familiarityThreshold*70,100)+'%';$('truth').textContent=(f.time>=72||err)?c.groundTruth:'HIDDEN';$('truth').className=err?'bad':'';$('reveal').hidden=c.id!=='failure'||state.revealed;$('explain').textContent=explanation(f,c,err);$('state-note').textContent=note(f,c,err);['d-pred','d-conf','d-fam','d-save'].forEach(id=>flash(id,id==='d-conf'&&c.id==='success'&&f.time===12));}
function signedPP(v){return (v>=0?'+':'')+(v*100).toFixed(1)+' pp'}
function updatePrefixTelemetry(c,f){const i=state.frameIndex,prior=i>0?c.frames[i-1]:null;const deltaP=prior?signedPP(f.probability-prior.probability):'BASE';const deltaC=prior?signedPP(f.confidence-prior.confidence):'BASE';const headroom=f.familiarityThreshold-f.familiarityScore;$('delta-p').textContent=deltaP;$('delta-conf').textContent=deltaC;$('fam-headroom').textContent=(headroom>=0?'+':'')+headroom.toFixed(3);$('fam-headroom').style.color=headroom>=0?'var(--green)':'var(--red)';$('ledger-count').textContent=`${i+1} / ${c.frames.length} OBSERVED`;$('rt-frame').innerHTML=`FRAME <b>${String(i+1).padStart(2,'0')}/${String(c.frames.length).padStart(2,'0')}</b>`;$('rt-frame').classList.remove('pulse');void $('rt-frame').offsetWidth;$('rt-frame').classList.add('pulse');['delta-p','delta-conf','fam-headroom'].forEach(id=>{const el=$(id);el.classList.remove('changed');void el.offsetWidth;el.classList.add('changed')});$('ledger-rows').innerHTML=c.frames.map((row,n)=>{const status=n<i?'seen':n===i?'current':'';const action=n<=i?row.action:'WAITING';return `<div class="ledger-row ${status}"><span>${row.time.toFixed(0)} h</span><b>${n<=i?pct(row.probability):'—'}</b><b>${n<=i?pct(row.confidence):'—'}</b><b class="ledger-action">${action}</b></div>`}).join('')}
function explanation(f,c,err){if(err)return `FROZEN CALL ${c.prediction} / ENDPOINT ${c.groundTruth} / RETAINED ERROR`;if(f.action==='STOP')return 'COMPLETE FROZEN STOPPING RULE PASSED';if(f.action==='ABSTAIN')return 'FAMILIARITY BOUNDARY EXCEEDED / EARLY AUTOMATION DISABLED';return 'COMPLETE STOPPING RULE NOT YET PASSED'}
function note(f,c,err){if(err)return 'GROUND TRUTH REVEALED / ERRONEOUS EARLY STOP';if(c.id==='success'&&f.time===12)return 'HIGH PREDICTIVE CONFIDENCE ALONE IS NOT SUFFICIENT';if(f.action==='STOP')return 'REMAINING SCHEDULED OBSERVATIONS NOT REQUIRED IN RETROSPECTIVE REPLAY';if(f.action==='ABSTAIN')return 'ABSTAIN → OBSERVE THROUGH ENDPOINT';return 'WAITING FOR ADDITIONAL FROZEN EVIDENCE'}
function revealFailure(){if(currentCase().id!=='failure')return;state.revealed=true;const f=currentFrame();evaluate(f,true);updateValues(f,currentCase());buildTimeline();$('audit-error').classList.add('visible')}
function animateChart(from,to){state.chartAnim={from,to,start:performance.now(),duration:reduced?0:520};requestAnimationFrame(chartLoop)}
function chartLoop(now){if(!state.chartAnim){drawChart(1);return}const a=state.chartAnim,p=a.duration===0?1:Math.min((now-a.start)/a.duration,1),ease=1-Math.pow(1-p,3);drawChart(ease,a.from,a.to);if(p<1)requestAnimationFrame(chartLoop);else state.chartAnim=null}
function drawChart(progress=1,from=state.frameIndex,to=state.frameIndex){const canvas=$('chart'),box=canvas.getBoundingClientRect(),dpr=devicePixelRatio||1;canvas.width=Math.max(1,box.width*dpr);canvas.height=Math.max(1,box.height*dpr);const x=canvas.getContext('2d');x.scale(dpr,dpr);const W=box.width,H=box.height,L=72,R=30,T=54,B=48,pw=W-L-R,ph=H-T-B,c=currentCase(),frames=c.frames,idx=to,xi=i=>L+(frames[i].time-12)/60*pw,yi=v=>T+(1-v)*ph;x.clearRect(0,0,W,H);x.font='600 14px ui-monospace,monospace';x.strokeStyle='#18242c';x.fillStyle='#8ba0ad';x.lineWidth=1;for(let j=0;j<=4;j++){const v=j/4,y=yi(v);x.beginPath();x.moveTo(L,y);x.lineTo(W-R,y);x.stroke();x.fillText((v*100).toFixed(0)+'%',10,y+5)}for(let i=0;i<frames.length;i++){x.fillStyle='#8094a0';x.fillText(frames[i].time.toFixed(0),xi(i)-9,H-18)}const cursorFrom=xi(Math.min(from,frames.length-1)),cursorTo=xi(idx),cursor=cursorFrom+(cursorTo-cursorFrom)*progress;x.fillStyle='rgba(5,8,11,.78)';x.fillRect(cursor,T,W-R-cursor,ph);x.fillStyle='#718692';x.fillText('UNOBSERVED',Math.min(cursor+14,W-130),T+22);x.setLineDash([4,4]);x.strokeStyle='#536773';x.beginPath();x.moveTo(L,yi(.5));x.lineTo(W-R,yi(.5));x.stroke();x.setLineDash([]);x.strokeStyle='#00e5ff';x.lineWidth=2;x.beginPath();for(let i=0;i<=idx;i++){let px=xi(i),py=yi(frames[i].probability);if(i===idx&&idx>from){const pp=frames[idx-1];px=xi(idx-1)+(xi(idx)-xi(idx-1))*progress;py=yi(pp.probability)+(yi(frames[idx].probability)-yi(pp.probability))*progress}if(i===0)x.moveTo(px,py);else x.lineTo(px,py)}x.stroke();for(let i=0;i<=idx;i++){if(i===idx&&idx>from&&progress<.15)continue;x.fillStyle=i===idx?'#e3f8ff':'#00e5ff';x.beginPath();x.arc(xi(i),yi(frames[i].probability),i===idx?5:4,0,Math.PI*2);x.fill()}x.strokeStyle='#00e5ff';x.lineWidth=1;x.beginPath();x.moveTo(cursor,T);x.lineTo(cursor,H-B);x.stroke()}
async function playCase(index,showcase=false){cancel();state.playing=true;const token=++state.token;$('play').disabled=true;$('showcase').disabled=true;$('pause').disabled=false;setRun(showcase?'FULL SHOWCASE':'CASE REPLAY');selectCase(index,false);await sleep(1100);const c=currentCase(),terminal=c.frames.findIndex(f=>f.time===c.terminalTime);for(let i=1;i<=terminal;i++){if(token!==state.token)return;goFrame(i,true);await sleep(1400)}if(c.id==='failure'){await sleep(1500);if(token!==state.token)return;revealFailure();await sleep(2800)}else await sleep(2600);if(token!==state.token)return;if(!showcase){cancel();return}if(index<DATA.cases.length-1){await sleep(700);return playCase(index+1,true)}showSummary();await sleep(3000);if(token===state.token)cancel()}
function showSummary(){$('summary').classList.add('visible')}
function toggleAudit(){$('terminal').classList.toggle('audit-open');requestAnimationFrame(()=>drawChart(1))}
init();
</script>
</body>
</html>
"""
