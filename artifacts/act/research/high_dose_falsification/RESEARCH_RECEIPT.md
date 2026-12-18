# GATES-ACT high-dose mechanistic and chronological research receipt

Evidence status: repeated nested development on 99 previously examined compound groups
(106 run groups). This is not independent confirmation. The canonical release and early-stopping
prohibition remain unchanged.

## Mechanistic falsification at 16/32 physical cells

All policies observe 12/28 treated response cells plus the four day-matched vehicle controls.

| Decision layer | Effect precision | Effect recall | Protected recall | Wrong decisions | Decisive coverage | Active-group sensitivity |
|---|---:|---:|---:|---:|---:|---:|
| Direct measured effects only | 100.00% | 79.17% | 100.00% | 0 | 42.86% | 97.59% |
| Adjacent high-dose threshold | 93.72% | 85.07% | 100.00% | 29 | 44.85% | 97.59% |
| Threshold plus quiet no-effect release | 93.72% | 85.07% | 98.43% | 37 | 59.40% | 97.59% |
| Full GATES agreement/release | 99.52% | 80.75% | 99.21% | 6 | 46.83% | 97.59% |

Incremental full GATES versus direct-only: +8 true effect cells, +2 false effect calls, +1.57
recall points (cluster-bootstrap 95% CI +0.58 to +2.66), +3.98 coverage points, 6 additional
wrong decisions, 4 missed effects, and zero additional active run groups. Only 1.95% of the full
system's confirmed true effect cells came from inference. The frozen AI-discovery gate is NO-GO.

The simple adjacent rule found 22 more true effects than full GATES, but caused 23 more wrong
decisions and reduced precision by 5.79 points. Thus GATES' verified contribution here is
selectivity/risk control, not additional compound discovery.

## Dose placement versus frozen conditional maximum variance

Direct measurement alone captured 79.17% of reference effect cells with the highest-three-dose
design versus 47.15% with conditional maximum variance: +32.02 recall points attributable to
measurement placement. Relative inference recovery favored conditional maximum variance by 26.92
points, leaving a net full-system high-dose advantage of +5.11 recall points, +4.69 precision
points, and 29 fewer wrong decisions. This decomposition shows that the dominant mechanism is the
fixed experimental design.

## Chronological high-dose-anchored adaptation

The frozen policy always measured ranks 6 and 7. At each later assay day it replaced rank 5 with
rank 4 only when earlier high-dose anchors showed an effect or an absolute temporal change of at
least 0.20. Every evidence cell preceded the selected batch; every run used four batches and 16
physical cells.

| Policy | Effect precision | Effect recall | Protected recall | Wrong decisions | Decisive coverage | Active-group sensitivity |
|---|---:|---:|---:|---:|---:|---:|
| Highest three doses | 99.52% | 80.75% | 99.21% | 6 | 46.83% | 97.59% |
| Chronological adaptive | 99.52% | 80.75% | 98.82% | 8 | 48.15% | 98.80% |

The adaptive-minus-fixed recall bootstrap interval was -3.46 to +3.45 points. The policy made 193
rank-4 substitutions across 318 eligible future batches: 5 gained rank-4-only effects, 28 lost
rank-5-only effects, 20 where both were effects, and 140 where neither was an effect. Net direct
effect capture fell by 23 cells. The chronological research gate is NO-GO.

## Independent BrainSphere evidence audit

The Carstens et al. public supplements describe a compatible longitudinal BrainSphere MEA assay,
but the spreadsheet exposes baseline, mapping, fitted-hit, and AC50 summaries rather than numeric
per-well dose-by-day responses. The trajectory supplements are graphical. The full raw data are
reported as available from the authors on reasonable request and are not possessed. Eligibility
therefore fails for independent GATES-ACT confirmation; figure digitization and invented well
identities remain prohibited.

## Decision

Do not modify the canonical GATES-ACT release. Preserve fixed conditional maximum variance as the
canonical acquisition policy and keep early stopping disabled. The high-dose result is a strong
development finding and an important experimental-design lesson, but it is not yet an independently
confirmed AI advantage.

## Reproduce

```bash
uv run python scripts/run_gates_act_high_dose_falsification.py
uv run python scripts/audit_gates_act_high_dose_falsification.py
uv run python scripts/run_gates_act_chronological_high_dose.py
uv run python scripts/analyze_gates_act_chronological_mechanism.py
uv run python scripts/audit_gates_act_chronological_high_dose.py
uv run python scripts/audit_gates_act_brainsphere.py
uv run pytest -q tests/test_high_dose_falsification.py tests/test_brainsphere_audit.py
```
