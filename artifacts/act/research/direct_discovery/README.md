# GATES-ACT direct-discovery research receipt

Run date: 2026-10-26  
Canonical release: unchanged  
Early stopping: disabled  
Evidence class: repeated nested development on 99 previously examined compound groups

## Decision

**NO-GO for canonical integration.** A fixed high-dose panel produced a large, independently
recomputed development improvement at the same response-cell budget, but its compound-cluster
bootstrap interval for effect-cell recall touches zero and no provenance-complete independent assay
was available. The source-aware controller remains retired. Conditional maximum variance remains the
canonical acquisition baseline.

## Matched benchmark

Each of 106 compound-run groups has 28 treated dose-time response cells. Every policy directly measures
12 treated cells and uses four common vehicle controls, for a physical budget of 16/32 assay cells.
Decision metrics use treated cells only. The assay-reference effect is the frozen absolute matched-control
log1p contrast threshold of 0.40; it is not an independently established toxicity label.

| Policy | Effect precision | Total effect recall | Protected recall | Decisive coverage | Selective risk | Wrong | Missed | Active-run sensitivity |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Frozen conditional maximum variance | 94.83% | 75.64% | 97.25% | 62.80% | 1.88% | 35 | 14 | 89.16% |
| Fixed ranks 5, 6, 7 | **99.52%** | **80.75%** | **99.21%** | 46.83% | **0.43%** | **6** | **4** | **97.59%** |
| Fixed maximin ranks 1, 4, 7 | 92.98% | 72.89% | 98.82% | 58.12% | 1.97% | 34 | 6 | 90.36% |
| Fixed middle-high ranks 3, 5, 7 | 96.31% | 76.82% | 99.02% | 59.67% | 1.13% | 20 | 5 | 93.98% |
| High-dose with nested matched-risk abstention | 99.52% | 80.75% | 98.23% | 55.80% | 0.66% | 11 | 9 | 97.59% |

Exact enumeration of all 35 three-rank contexts gave mean effect recall 66.35%, range 37.52%--80.75%.
The high-dose context is the maximum, but it was generated post hoc and is not selected independent
evidence.

For fixed ranks 5, 6, 7 minus conditional maximum variance, the 10,000-resample compound-cluster
bootstrap estimates were:

- total effect recall: +5.29 percentage points, 95% CI 0.00 to +11.26;
- confirmed-effect precision: +4.76 points, 95% CI +2.45 to +7.54;
- selective risk: -1.44 points, 95% CI -2.06 to -0.88;
- active-run sensitivity: +8.49 points, 95% CI +3.23 to +15.00.

The direction held within both represented sources under cross-fitted development evaluation: effect
recall rose from 73.48% to 79.17% in Legacy EPA and from 77.96% to 82.45% in Phase1; active-run
sensitivity rose from 92.16% to 96.08% and from 84.38% to 100%, respectively. These are not
leave-source-out or new-laboratory tests.

## Mechanism and failures

The frozen conditional-maximum-variance contexts used ranks `(3,5,6)` in four folds and `(2,5,6)` in
one; none measured rank 7. Of 509 reference-effect cells, 403 (79.17%) occurred at ranks 5--7 and 190
were at rank 7 alone. The high-dose design therefore moved prevalent effects from uncertain inference
to direct observation: direct-effect capture rose from 47.15% to 79.17%. This is a decision-target
mismatch in generic maximum variance, not evidence that the residual forecaster improved.

Two active Legacy EPA groups remained uncalled: piperonyl butoxide and thiacloprid. The H2 attempt to
spend the lower risk on additional no-effect calls increased coverage by only 8.96 points, below its
locked 10-point gate, and increased wrong decisions from 6 to 11. H2 is rejected.

## External evidence audit

- Roberts/HESI publisher supplements are genuine independent files, but expose anonymous site means,
  not named laboratories, plates, wells, cultures, replicates, or treatment sequence. The official EPA
  record is the Shafer/EPA contribution only and returned HTTP 401. No HESI outcome entered a model.
- Kapucu (`10.12751/g-node.wvr3jf`, CC BY 4.0) has longitudinal untreated maturation plates, while its
  pharmacology uses separate plates at one mature time and mostly one concentration per compound. It
  cannot confirm longitudinal compound dose-time acquisition.
- Saavedra (`10.23719/1518437`) was downloaded from EPA and hash verified, but its workbook has no
  plate/well or stable cross-concentration replicate identities and contains 2--6 treatment values per
  row rather than a uniform six. Its frozen transfer calculation is preserved but explicitly rejected
  after audit (`NO-GO_DATA_INELIGIBLE`).

Therefore genuinely independent confirmation was **not achieved**.

## Competitor parity

Three-Pointer was pinned at commit `6c5007237cf29031cb670ef952ec2974c5f3235e` and its final verifier
passed over 251 inputs and 9,168 numeric citations without new fitting. On its published sparse
concentration-response task, its closed loop reports 925 decisions, 69 wrong, and 12,119/28,080 wells.
In its matched three-point reporting lane, AnchorBoost reports 914 decisions, 84 wrong, and 12,031 wells
versus measured-only 818, 75, and 13,503. The paired cost saving is 10.90% (95% CI 7.67%--14.23%).

That task is not identical to the GATES-ACT fixed dose-by-day effect-discovery task, so no head-to-head
superiority claim is made. AnchorBoost remains the acknowledged stronger public baseline on its own
benchmark.

## Next justified experiment

Freeze ranks 5, 6, 7 before acquiring a named-plate, replicate-level external neural MEA panel, then
compare it once against frozen conditional maximum variance with identical controls, concentrations,
days, and physical response-cell costs. If HESI row-level records become legitimately accessible, first
freeze named-laboratory partitions and an acute concentration-response endpoint; do not reinterpret the
study as chronological screening. Until either is possible, this hypothesis remains development-only.

## Reproduction

```bash
uv sync --extra dev
uv run python scripts/run_gates_act_direct_discovery.py
uv run python scripts/analyze_gates_act_direct_discovery.py
uv run python scripts/audit_gates_act_direct_discovery.py
uv run python scripts/run_gates_act_saavedra_acute.py
uv run python scripts/audit_gates_act_saavedra_acute.py
uv run --directory .codex-build/ooc-evaluation-audit python paper_final_verify.py verify
uv run pytest tests/test_direct_discovery.py tests/test_saavedra_acute.py
uv run python scripts/verify_gates_act_core.py
```

Machine-readable primary receipts are `direct_discovery_summary.json`,
`direct_discovery_audit.json`, `direct_discovery_mechanism.json`,
`../external_evidence/saavedra_independent_audit.json`, and
`../competitor_parity/three_pointer_current_receipt.json`.
