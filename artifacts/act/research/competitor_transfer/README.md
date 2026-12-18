# GATES-ACT competitor-transfer research receipt

Evidence class: nested development and public-benchmark reproduction. This directory does not alter
the frozen canonical GATES-ACT release, and none of its results authorize early stopping.

## Public methods reproduced

- Three-Pointer, `logxio/ooc-evaluation-audit`, commit
  `6c5007237cf29031cb670ef952ec2974c5f3235e`, MIT. Its 87-file strong-baseline verifier and
  `chip_forecast.py --check` passed. AnchorBoost is attributed to Yan Su / Three-Pointer.
- NeuroChip Twin, `Agnuxo1/neurochip-twin`, commit
  `f9848800dfab66a8bc005e6b3087153eeaabe9ac`, MIT. Its numerical-document audit passed; the bundle
  verifier failed at 16/17 because the committed `data_bundle/transform.json` SHA-256
  (`a3d8ddb...60389dc0`, 3,435 bytes) does not match its manifest entry (`4310262...b7ea6cae`, 3,585
  bytes). This upstream integrity defect is preserved rather than repaired locally. Its deterministic
  R2 sparse-context protocol is attributed to Francisco Angulo de Lafuente / NeuroChip Twin.
- NeuroForecast, `SaltyTaro/neuroforecast`, commit
  `3c2f55281d06703a4726fe349c59b6419611dd54`, MIT. Its verifier matched all 436 published values to
  the released case-level evidence tables.

No competitor source file is copied into GATES-ACT. The NFA loader and deterministic context replay
are independent ports of the public protocol; method attribution is retained in source docstrings and
this receipt.

Mechanisms reviewed were: Three-Pointer's interpolation-anchored exhaustive-design residual learner
and static decision chain; NeuroChip Twin's interpolation-gated conditional neural process, local
attention, conformal abstention and DoseCompass acquisition; and NeuroForecast's Extra Trees day-5/7
forecast, joint batch/chemical holdout, chronological recalibration and shift refusal. The evidence led
to three engineering choices: retain interpolation as a serious baseline; prefer the already-proven
conditional maximum-variance acquisition to a novel policy without a matched win; and require
group-aware recalibration plus abstention under shift. The CNP, Extra Trees and residual learner were
not added merely for complexity because their transferable advantage was not demonstrated here.

## Results

1. **AnchorBoost transfer (H1): NO-GO.** On 99 compound groups and every one of 35 four-dose designs,
   the nested interpolation-anchored residual model had MAE 0.16941 versus frozen GATES 0.16716
   (−1.34% relative improvement; paired difference +0.00224, 95% CI −0.00105 to +0.00551; one of five
   fold wins). Hidden-effect recall rose 6.74 points, but the primary forecast gate failed.
2. **Public identical-task comparison (H1b): NO-GO for GATES.** On 170 seven-level NFA chemicals at
   k=3, released AnchorBoost MAE was 1.14554 and rank-GATES was 1.32104. Paired GATES−AnchorBoost was
   +0.17550 (95% CI +0.13238 to +0.23272); GATES lost all four folds. The independent interpolation
   replay matched the released baseline to maximum absolute error `1.33e-7`.
3. **Agreement triage (H6): exploratory GO, not confirmation.** Under fold-local conditional
   maximum-variance selection at the same 16/32 response-cell budget, model agreement achieved 87.35%
   confirmed-effect precision versus 83.06% for GATES, with identical 95.91% protected recall, 31.37%
   versus 28.71% decisive coverage, and 32 versus 42 wrong decisions. The compound-bootstrap precision
   difference was +4.31 points (95% CI +0.90 to +8.44; 99 groups). Because this extension was formulated
   after inspecting H6 development evidence, it requires a fresh compound panel before canonical use.
4. **Why agreement helps.** At the selected 16/32 design, both models made a same-sign effect call on
   166 hidden cells; 145 were true effects (87.35%). Agreement deferred 17 GATES-only calls: 10 false
   discoveries and seven true-effect calls. The removed false calls were all weak/subthreshold outcomes
   (six at absolute effect below 0.20 and four at 0.20-0.40), while the deferred true calls were moderate
   outcomes (four at 0.40-0.60 and three at 0.60-1.00); no effect at or above 1.00 was removed. There were
   no opposite-sign joint effect calls. False discoveries were removed from six compound groups (at most
   two per group); true calls were deferred in seven groups (one per group). By day, false removals were
   0/4/2/4 at DIV 5/7/9/12; by hidden dose rank they were 1/2/7 at ranks 2/4/7. The result is therefore
   selective filtering, not new effect discovery. The independent code-path audit in
   `agreement_mechanism_audit.json` passed every count and primary metric check; the complete 99-group
   decomposition is `mechanism_compound.csv`.
5. **Risk-coverage behavior.** At matched decisive coverage targets of 10%, 20%, 30%, 40% and 50%,
   agreement selective risk was respectively 12.94%, 7.67%, 6.55%, 5.31% and 5.01%; GATES risk was
   16.94%, 10.88%, 8.40%, 6.90% and 6.09%. At the locked 95% protected-recall target, agreement had
   87.35% precision, 95.91% actual protected recall, 31.37% coverage, 6.02% risk and 32 wrong decisions;
   GATES had 83.06%, 95.91%, 28.71%, 8.62% and 42. The compound-bootstrap selective-risk difference was
   -2.61 points (95% CI -4.78 to -0.64). Full prespecified curves are the `risk_coverage_*.csv` files.

   | Recall target | Method | Precision | Actual recall | Coverage | Risk | Wrong |
   |---:|---|---:|---:|---:|---:|---:|
   | 99.0% | agreement / GATES | 87.35 / 83.06 | 98.88 / 98.51 | 13.86 / 18.10 | 10.21 / 11.40 | 24 / 35 |
   | 97.5% | agreement / GATES | 87.35 / 83.06 | 97.03 / 97.40 | 21.82 / 20.75 | 7.84 / 10.80 | 29 / 38 |
   | 95.0% | agreement / GATES | 87.35 / 83.06 | 95.91 / 95.91 | 31.37 / 28.71 | 6.02 / 8.62 | 32 / 42 |
   | 92.5% | agreement / GATES | 87.35 / 83.06 | 94.05 / 93.68 | 39.39 / 44.46 | 5.54 / 6.37 | 37 / 48 |
   | 90.0% | agreement / GATES | 87.35 / 83.06 | 91.08 / 91.45 | 52.42 / 56.01 | 5.06 / 5.68 | 45 / 54 |

   | Coverage target | Method | Precision | Actual recall | Actual coverage | Risk | Wrong |
   |---:|---|---:|---:|---:|---:|---:|
   | 10% | agreement / GATES | 87.35 / 83.06 | 99.63 / 100.00 | 10.02 / 10.79 | 12.94 / 16.94 | 22 / 31 |
   | 20% | agreement / GATES | 87.35 / 83.06 | 98.14 / 97.77 | 19.99 / 20.05 | 7.67 / 10.88 | 26 / 37 |
   | 30% | agreement / GATES | 87.35 / 83.06 | 95.54 / 95.54 | 29.72 / 30.19 | 6.55 / 8.40 | 33 / 43 |
   | 40% | agreement / GATES | 87.35 / 83.06 | 94.42 / 94.05 | 39.98 / 40.15 | 5.31 / 6.90 | 36 / 47 |
   | 50% | agreement / GATES | 87.35 / 83.06 | 92.19 / 92.57 | 49.47 / 49.41 | 5.01 / 6.09 | 42 / 51 |
6. **Release-stratified robustness: strict NO-GO.** In the original cross-fitted predictions, agreement
   improved precision and decision risk in both EPA release strata, but phase-1 protected recall was
   96.06% versus 96.85% for GATES (one additional missed effect), failing the locked no-recall-loss gate.
   In the harsher source-only training test, legacy-to-phase1 agreement tied precision at 96.30% and was
   worse on recall (90.73% versus 92.05%), risk (5.56% versus 4.64%) and wrong decisions (17 versus 15).
   Phase1-to-legacy was favorable (64.23% versus 51.98% precision; 72 versus 111 wrong decisions), but
   the asymmetry fails the locked bidirectional gate. Release strata are neither new data nor independent
   laboratories.

## Independent-data audit

No accessible dataset satisfied the complete external-confirmation contract. The machine-readable audit
is `external_dataset_eligibility.json`.

- Kapucu (`10.12751/g-node.wvr3jf`, CC BY 4.0) is genuinely external and longitudinal only for untreated
  maturation: two hPSC plates cover DIV 3-66 and one rat plate covers DIV 2-35. Pharmacology was conducted
  on separate plates at a single mature day (human DIV 29, rat DIV 22). It cannot validate longitudinal
  compound decisions, and the two human plates do not establish laboratory or differentiation-batch
  independence.
- The 2026 HESI study is the strongest next external branch: 10 pro-seizurogenic compounds and three
  controls were tested across seven laboratories and three continents. EPA's catalog labels its Shafer-lab
  record public, but the only Clowder page redirected to login and both metadata and file-list APIs returned
  HTTP 401 on 2026-10-26. Plate, concentration, treatment-order and row-level outcome audits therefore
  cannot be completed. No reused EPA record was substituted.
- The Ulaszek compilation contains manually digitized published means without consistent plate/replicate
  identity; HeCaToS is repeated-dose cardiac/hepatic destructive multi-omics with incompatible endpoints
  and costs. Neither is valid confirmation for this decision task.

The strongest generalizable development result is narrower than the headline: independent model
agreement lowers false-discovery risk across the locked risk-coverage curve by deferring weak calls, but
its benefit does not survive the strict bidirectional source-shift criterion. There is no independent
confirmation and no basis for a canonical change.

## Reproduction

From the repository root:

```bash
.venv/bin/python scripts/run_gates_act_competitor_transfer.py
.venv/bin/python scripts/audit_gates_act_competitor_transfer.py
.venv/bin/python scripts/run_gates_act_agreement_triage.py
.venv/bin/python scripts/audit_gates_act_agreement_triage.py
.venv/bin/python scripts/run_gates_act_agreement_diagnostics.py
.venv/bin/python scripts/audit_gates_act_agreement_diagnostics.py
.venv/bin/python scripts/run_gates_act_source_shift_agreement.py
.venv/bin/pytest -q
.venv/bin/ruff check .
```

For the public identical-task diagnostic, clone the pinned Three-Pointer commit and pass the checkout:

```bash
git clone https://github.com/logxio/ooc-evaluation-audit /tmp/ooc-evaluation-audit
git -C /tmp/ooc-evaluation-audit checkout 6c5007237cf29031cb670ef952ec2974c5f3235e
.venv/bin/python scripts/run_gates_act_nfa_head_to_head.py /tmp/ooc-evaluation-audit
```

The canonical conclusion is **no release change**. Conditional maximum variance remains the acquisition
policy, early stopping remains disabled, and the agreement rule is retained only as a locked candidate
for prospective or genuinely fresh compound-level confirmation. AnchorBoost remains the acknowledged
winner on its published sparse-concentration task; no head-to-head claim is made without exact task and
cost parity. The next justified branch is to obtain the HESI row-level archive (preferably the full
seven-laboratory release), lock compound overlap and plate-level partitions before reading outcomes, and
test agreement as a frozen rule for acute effect discovery and laboratory-shift robustness—not session
savings. If that archive remains inaccessible, the Kapucu processed tables support only a separately
named maturation/species-shift calibration study, not a substitute confirmation.
