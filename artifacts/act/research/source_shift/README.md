# GATES-ACT source-shift research receipt

Locked protocol: `protocols/gates_act_source_shift_controller.md`  
Run date: 2026-10-26  
Canonical release: unchanged  
Early stopping: disabled

## Evidence classes

- **Independent access/provenance audit, not outcome confirmation:** Roberts et al. publisher
  supplements (`mmc1.pptx`, `mmc2.xlsx`, `mmc3.xlsx`).
- **Nested development evidence:** 99 previously examined compound groups and 1,696 held-out response
  cells per policy at the frozen conditional-maximum-variance budget of 16/32 response cells.
- **Independent confirmation:** none. The 76 previously examined confirmation groups were not used.
- **Untested:** deployment to a previously unseen laboratory and chronological laboratory savings.

## HESI access result

The three open publisher supplements were obtained from Elsevier's article CDN and match the locked
SHA-256 hashes in `hesi_supplement_audit.json`. The article reports 13 compounds and seven laboratories,
but the accessible numeric supplements contain 11 compound sheets per species, anonymous ordinal sites,
and site-level means only. They omit plate/well, replicate, culture-batch, timing/treatment sequence,
baseline-normalization provenance, and named site-to-laboratory mapping. The human linopirdine sheet
duplicates `Site 4` in the nominal fifth-site column. Pilocarpine and strychnine use differing nominal
concentrations across sites. The EPA DOI record is explicitly the Shafer/EPA contribution—one of seven
laboratories—and its Clowder page and data APIs required login (HTTP 401 on 2026-10-26).

Therefore these files are not a provenance-safe seven-laboratory panel. They cannot establish
within-laboratory compound generalization, new-laboratory transfer, or chronological dose-time screening.
No numeric HESI outcome was used to train, calibrate, select, or test a GATES-ACT model.

## Locked controller comparison

All policies used identical held-out cells and the same acquisition budget. Calibration used other outer
folds only; source-calibrated variants additionally restricted calibration to the target assay source.

| Recall-calibrated policy | Effect precision | Effect-call recall | Protected recall | Decisive coverage | Selective risk | Wrong | Missed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frozen GATES/global | 83.06% | 56.51% | 95.91% | 28.71% | 8.62% | 42 | 11 |
| Always agreement/global | 87.35% | 53.90% | 95.91% | 31.37% | 6.02% | 32 | 11 |
| Always agreement/source-calibrated | **87.35%** | 53.90% | **95.91%** | **33.61%** | **5.61%** | **32** | **11** |
| Source-blind activation controller | 85.38% | 54.28% | 95.54% | 31.37% | 6.95% | 37 | 12 |
| Source-aware activation controller | 83.43% | 54.28% | 95.54% | 33.79% | 7.16% | 41 | 12 |

Versus frozen GATES, source-calibrated agreement changed precision by +4.31 percentage points in the
group bootstrap (95% CI +0.87 to +8.42), selective risk by -3.04 points (95% CI -5.10 to -1.23), and
wrong decisions by -10.11 on average across bootstrap resamples (95% CI -20 to -1; observed -10).

The result held directionally in both sources under within-source outer-fold evaluation:

| Source | Policy | Precision | Protected recall | Coverage | Risk | Wrong |
|---|---|---:|---:|---:|---:|---:|
| Legacy EPA | Frozen GATES | 77.32% | 95.07% | 29.29% | 8.84% | 29 |
| Legacy EPA | Source-calibrated agreement | 80.90% | 95.07% | 35.00% | 6.12% | 24 |
| Phase1 external | Frozen GATES | 89.53% | 96.85% | 27.60% | 8.18% | 13 |
| Phase1 external | Source-calibrated agreement | 94.81% | 96.85% | 30.90% | 4.49% | 8 |

Source calibration itself did **not** demonstrate an incremental advantage over global agreement:
precision was identical, observed wrong decisions were identical, and the bootstrap selective-risk
difference was -0.40 points with a 95% CI from -1.13 to +0.31. Its observed gain was 2.24 points of
decisive coverage at the same 32 wrong decisions.

## Shift conclusion and decision

The activation controller is a **NO-GO** despite clearing its narrow prespecified gate against frozen
GATES: it is inferior to the simpler always-on agreement policy on precision, risk, and wrong decisions.
The pre-existing strict leave-one-source-out stress test also remains a **NO-GO**. Agreement helped when
transferring Phase1→Legacy (72 versus 111 wrong decisions), but harmed Legacy→Phase1 (17 versus 15 wrong;
protected recall 90.73% versus 92.05%). Thus within-source cross-validation is not evidence of safe
new-laboratory transfer.

The strongest generalizable development result is the simpler agreement rule, not the source-aware
controller. It improves the first-place case by showing a reproducible, statistically supported reduction
in decision risk at a fixed response-cell budget across both represented sources. It does **not** justify
canonical integration, independent source-shift claims, early stopping, or session-savings claims.

## Reproduction

```bash
uv sync --extra dev
uv run python scripts/audit_gates_act_hesi_supplements.py
uv run python scripts/run_gates_act_source_aware_controller.py
uv run python scripts/audit_gates_act_source_aware_controller.py
uv run pytest tests/test_source_aware_controller.py
```

Machine-readable outputs:

- `hesi_supplement_audit.json`
- `source_aware_controller_summary.json`
- `source_aware_controller_aggregate.csv`
- `source_aware_controller_by_source.csv`
- `source_aware_controller_calibration.csv`
- `source_aware_controller_decisions.parquet`
- `source_aware_controller_audit.json`

Next justified branch: obtain replicate-level, named-laboratory HESI records from the article authors or
an authenticated official archive, freeze whole-laboratory endpoints before access, and run a single
leave-laboratory-out confirmation. Until then, use global agreement only as development evidence and
retain the frozen conditional-maximum-variance acquisition policy.
