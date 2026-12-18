# GATES-ACT final scientific defense brief

Evidence labels used below:

- **Canonical independent:** frozen acquisition evidence on 76 external compound groups.
- **Exploratory development:** 99 previously examined compound groups / 106 run groups.
- **Independent confirmation pending:** preregistered HESI or BrainSphere evaluation; no claim yet.

## The defensible case in 90 seconds

GATES-ACT is a fail-closed experimental decision system for longitudinal neural MEA assays. Its
canonical contribution is not a claim of early stopping: it allocates a laboratory-constrained
measurement budget, predicts unmeasured dose-time responses, quantifies uncertainty, protects
biological-effect recall and abstains when evidence is insufficient. Across 76 external groups, the
frozen conditional-maximum-variance policy achieved 97.87% protected effect recall and the lowest
group-weighted NRMSE, 0.334. Its 32.04% precision exposes the cost of conservative effect protection under
shift rather than hiding it.

The final exploratory falsification found a striking experimental-design result: measuring the
three highest doses directly captured 79.17% of effect cells and 81/83 active run groups. Adding
GATES increased cell recall to 80.75% and coverage to 46.83% at 99.52% precision, but discovered no
additional active run group. A truth-informed oracle could add only two active groups, and legal
scores could not identify them. We therefore stopped algorithmic searching, kept the independently
supported canonical policy, and converted the negative result into an auditable decision workflow.

That is the scientific claim: GATES-ACT distinguishes what measurement design discovers, what AI
infers, what remains uncertain, and what the evidence does not authorize. Every cell has a traceable
ledger; every release gate can fail closed; no retrospective cell omission is called a saved well or
session.

## Ten hardest objections

### 1. Why is conditional maximum variance canonical when exploratory fixed high dose looks better?

Because evidence class outranks the development headline. Conditional maximum variance was frozen
and evaluated on 76 external groups, where it achieved 97.87% protected recall, 0.334 pooled NRMSE,
and significant recall gains over fixed sentinels (+2.46 points, paired sign-flip p=0.00187) and
random (+1.67 points, p=0.00318). Highest-three-dose results were derived after examining 99
development compound groups represented by 106 run groups. On that exposed set it is genuinely better—99.52% precision, 80.75% cell
recall and 97.59% active-group sensitivity versus 94.83%, 75.64% and 89.16% for conditional maximum
variance—but changing the release on post-hoc evidence would violate the validation hierarchy.

### 2. Why not call the high-dose design the new scientific contribution?

It is a strong hypothesis and design lesson, not an independently confirmed contribution. Direct
high-dose measurement accounts for 79.17 recall points; GATES adds only 1.57 points. The result is
retained as exploratory development evidence and has a frozen external-confirmation protocol.

### 3. What does AI contribute beyond direct observation?

At the fixed-high-dose budget, GATES added eight true hidden-cell effect calls and two false effect
calls, increasing recall from 79.17% to 80.75% and decisive coverage from 42.86% to 46.83%. The
cluster-bootstrap recall gain was +1.55 points, 95% CI +0.58 to +2.66. It added zero active run
groups and introduced six wrong decisions, so we claim calibrated selective inference and abstention,
not superior compound discovery.

### 4. Is 99.52% precision just a consequence of abstaining on difficult cells?

Largely, yes, and coverage is reported beside it. Highest-three GATES is decisive on 46.83% of
treated cells; direct-only is decisive on 42.86%; conditional maximum variance reaches 62.80% but at
94.83% precision and 35 wrong decisions. The system exposes this risk-coverage tradeoff rather than
presenting precision alone.

### 5. Did fixed high dose miss biologically important lower-dose or delayed effects?

It missed two of 83 active run groups. Thiacloprid had one rank-4 day-1 response of +0.646;
piperonyl butoxide had one rank-4 day-3 response of -0.455. Both were lower-dose-only and transient;
the latter also met the frozen delayed definition. GATES abstained on both cells rather than releasing
an incorrect no-effect decision. These may matter biologically, but two single-cell patterns on one
source do not support a new acquisition policy.

### 6. Could a better model identify those two missed compounds from the 16 legal observations?

There is no evidence that it can. Among 25 high-dose-negative groups, the maximum observed high-dose
response produced AUROC 0.435 and average precision 0.127; saved out-of-fold model agreement produced
AUROC 0.217 and average precision 0.075. The two positives ranked 23rd/6th by observed response and
17th/22nd by agreement. With only two positives these estimates are unstable, but they decisively do
not justify another threshold or model search.

### 7. What is the oracle ceiling and why stop searching?

A truth-informed, three-treated-doses-per-day oracle directly captures 446/509 effect cells, 87.62%,
versus 79.17% direct high dose and 80.75% full high-dose GATES. Yet its compound-level ceiling adds
only two active groups, +2.41 sensitivity points. The prespecified method gate required at least five
missed groups or five sensitivity points plus legal AUROC >=0.80 and average precision >=0.30. Every
substantive condition failed. Further searching would optimize exposed data, not science.

### 8. Why is early stopping disabled when the project is called adaptive?

Adaptation includes measurement selection, uncertainty and abstention; it does not require unsafe
termination. Of three external candidate validation stops, two were unsafe. The exact one-sided 95%
unsafe-rate upper bound is 98.3%, far above the 5% release limit. At least 59 eligible zero-failure
stops would be needed even for the minimum statistical gate. The released action is COMPLETE OR
ABSTAIN, and claimed physical-session savings are exactly zero.

### 9. Are the “effects” independently established neurotoxicity?

No. They are full-assay reference calls from normalized neural-MEA response cells at the frozen
absolute 0.40 threshold. They support assay-screening decisions, not causal human neurotoxicity.
External chemical labels are never substituted for the measured endpoint, and the defense must use
“assay-reference effect,” not “toxic compound,” unless independent biology establishes toxicity.

### 10. Why should judges consider GATES-ACT beside Three-Pointer?

Three-Pointer deserves explicit credit: on its released sparse-concentration task, AnchorBoost made
925 reported calls with 69 wrong calls using 12,119/28,080 wells; versus its measured-only lane it
added 96 calls and used 1,472 fewer wells, a 10.90% relative saving. On the identical public NFA
forecast task, AnchorBoost beat our rank-GATES MAE 1.146 versus 1.321. GATES-ACT does not claim to
win that task. Its distinct contribution is longitudinal dose-time decision control under source
shift: group-disjoint external validation, calibrated abstention, explicit unsafe-stop rejection,
physical scheduling constraints, and a row-level audit trail. The competitive case is a safer and
more scientifically falsifiable laboratory controller, not an invented cross-task accuracy win.

## Closing line

“Our strongest result is not that AI replaces a good experiment. It is that GATES-ACT tells the
scientist exactly which discoveries came from the experiment, which came from calibrated inference,
and which decisions the evidence is not strong enough to make.”

## Exact denominator and evidence ledger

| Defense claim | Exact denominator | Frozen source |
|---|---|---|
| Canonical 97.87% recall, 32.04% precision, 0.334 NRMSE | Equal-weight mean of within-group metrics across 76 external compound groups: 17 Phase-1, 6 Brown, 53 Tipping; decision rounds 2 and 3 | `artifacts/act/canonical/group_metrics.csv`, `core_evidence.json` |
| Canonical baseline differences | 76 paired compound-group differences for each comparator | `artifacts/act/canonical/paired_comparisons.csv` |
| Highest-three GATES precision | 411 correct effect calls / 413 total effect calls = 99.52% | `high_dose_falsification_summary.json` |
| Highest-three GATES effect recall | 411 confirmed reference effects / 509 reference effect cells = 80.75% | same source |
| Highest-three GATES protected recall | 505 effects not released as no-effect / 509 reference effect cells = 99.21% | same source |
| Highest-three GATES coverage and errors | 1,390 decisive / 2,968 treated response cells = 46.83%; 6 wrong = 2 false effects + 4 missed effects | same source |
| Direct-only high-dose result | 403 observed effects / 509 = 79.17%; 403/403 effect precision; 1,272 observed treated / 2,968 treated cells; 81/83 active run groups | same source |
| Physical high-dose budget | Per run: 12/28 treated response cells plus four vehicle anchors = 16/32 physical cells; 106 run groups | same source |
| Oracle opportunity | 446/509 directly measurable effect cells = 87.62%; two additional active run groups beyond 81/83 = +2.41 points | `scientific_opportunity/opportunity_summary.json` |
| Stopping safety | 2 unsafe / 3 external candidate validation stops; exact one-sided 95% upper bound 98.3%; 59 zero-failure stops needed for a 5% bound | `artifacts/act/canonical/core_evidence.json` |
| Source-shift failure | Legacy→Phase1: 33 target groups, 576 evaluated rows; agreement 90.73% protected recall and 17 wrong versus GATES 92.05% and 15 wrong. Reverse direction: 66 groups, 1,120 rows; asymmetrically favorable but insufficient for the bidirectional gate | `competitor_transfer/agreement_leave_source_out.json` |
| Three-Pointer comparison | Released sparse-design task: 925 calls, 69 wrong, 12,119/28,080 wells; matched measured-only lane 818 calls, 75 wrong, 13,503 wells | `competitor_parity/three_pointer_current_receipt.json` |

The canonical percentages are group-weighted means, not one pooled response-cell confusion matrix.
The exploratory highest-dose percentages are pooled treated response-cell counts. Never place those
numbers in one table without the evidence-class and denominator columns.

## Submitted-artifact contradiction audit

No submitted file was modified during this audit. Proposed corrections and operational mitigations:

1. **Canonical demo, material ambiguity:** before its replay decision round, the UI displays
   `Release action = COMPLETE` while `Replay candidate = CONTINUE`. This can imply an immediate
   completion decision. Safest defense action: do not use an intermediate round for the release
   explanation. Set round 4, or verbally state that COMPLETE means “complete the scheduled assay.”
   Future code correction: show `CONTINUE / COMPLETE ASSAY` until the final replay decision exists.
2. **Historical savings, confusion risk:** the collapsed v2 expander reports a retrospective 5.36%
   session reduction, while the canonical acceptance card correctly reports 0% actual session
   savings. Keep the expander closed. If asked, label 5.36% as frozen historical replay evidence,
   never the released result.
3. **Canonical precision denominator:** the report and slide 5 show 32.04% without saying on-slide
   that it is an equal-weight mean across 76 group-level precisions. State that denominator aloud.
4. **Deck release equation wording:** slide 4 says the risk bound “reaches 5%.” The mathematically
   correct gate is `upper bound <= 5%`; current evidence is 98.3%. State the inequality aloud.
5. **Competitor-study timing:** the submitted report dated 24 October says public finalist
   implementation detail was incomplete. The later audit verified Three-Pointer at current main
   commit `6c500723…`. Do not repeat the report's time-bound statement in the defense; use the pinned
   reproduction and concede AnchorBoost's win on its own task.
6. **Cross-task comparison:** the report's related-method discussion is not an identical-task
   comparison with Three-Pointer. Never juxtapose its well savings with GATES-ACT's response-cell
   budget as if costs or endpoints matched.
7. **Duplicate-file hazard:** the repository contains older GATES PDFs with similar names. Present
   only `output/pdf/GATES_ACT_Technical_Report.pdf`; the 12- and 16-page `GATES_Technical_Report`
   files are the earlier GATES project.
8. **Development evidence visibility:** the submitted report and deck predate the highest-dose
   falsification. Present those results only inside the separate research audit with its visible
   “not independent confirmation” banner.
9. **Canonical export scope:** the canonical application has no explicit evidence-ledger download
   control. Do not promise an export from that screen. Use the separate research audit's tested
   28-row CSV download for the traceability demonstration; adding a canonical export would be a
   post-submission product change and is not required for the defense.

Visual inspection found no clipped text, broken equations, overlapping elements or missing slide
content in the five-page GATES-ACT report or eight-slide defense deck.

## Judge-facing demonstration sequence

1. **Evidence boundary, 20 seconds.** Open the canonical GATES-ACT tab. Point to 76 external groups,
   97.87% group-weighted protected recall, 32.04% group-weighted precision, 0.334 NRMSE, the 98.3%
   unsafe-risk bound and 0% actual session savings. Keep the v2 expander closed.
2. **Acquisition and safety, 30 seconds.** Show conditional maximum variance and current-day
   feasibility. Set the replay to round 4 before discussing the action. Say STOP is disabled and the
   released actions are complete the assay or abstain.
3. **Hide the reference, 45 seconds.** Open the separate scientific audit on its default bifenthrin
   case. Keep reference reveal off. Show 12/28 treated cells plus four vehicles, the two saved
   out-of-fold predictions, their disagreement, the calibrated release margin and NEEDS MORE EVIDENCE.
4. **Reveal and audit, 45 seconds.** Reveal bifenthrin's full assay. It contains 10 reference effect
   cells; GATES confirms nine, including one correct hidden effect, makes zero wrong decisions and
   defers 15 hidden cells. Download the 28-row ledger and show that every decision is traceable.
5. **Expose failure, 35 seconds.** Switch to thiacloprid. Reveal the single rank-4 day-1 effect. It
   was not identified, but GATES deferred it rather than releasing no-effect. State that the two
   residual active groups were not identifiable from legal scores and triggered the stop-search gate.
6. **Falsification table, 35 seconds.** Direct high dose gives 79.17% recall; GATES gives 80.75%.
   State the exact increment: eight true inferred effects, two false effects, +1.57 recall points,
   six wrong decisions and zero additional active run groups.
7. **Close, 20 seconds.** Return to the canonical acceptance gate. No physical savings, no early
   stopping, no cross-task victory. New HESI or BrainSphere outcomes reopen validation only after the
   frozen eligibility protocol passes.

## Final readiness verdict

**GO for the defense and for the separate research demonstration, with operational guardrails.**

The research demo passes startup, interaction, reference redaction, explicit CSV download and
fail-closed evidence loading. The canonical app starts and its policy, round, imaging and original
GATES controls respond without browser errors. The submitted report and deck render cleanly.

Remaining blockers are presentation risks rather than scientific or runtime failures:

- do not demonstrate the canonical intermediate-round `COMPLETE` label;
- keep the historical v2 savings expander closed;
- use the release manifest to avoid opening an older GATES PDF;
- use the research audit, not the canonical application, for the CSV-download demonstration;
- present at a viewport of at least 1280 pixels; at 900 pixels the canonical metric values and the
  audit comparison table truncate horizontally even though controls remain functional;
- state the group-weighted canonical denominator every time 32.04% or 97.87% is shown;
- present Three-Pointer only on its own task and cost definition.
