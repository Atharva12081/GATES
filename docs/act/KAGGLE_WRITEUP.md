# GATES ACT Choose the next neural assay measurement

**Prioritize dose-time measurements and keep unsupported early stops out of the workflow.**

**Category: Tool & Platform**  
**Author: Atharva Parande**  
**Status: Post-competition revision, 29 November 2026, using existing frozen evidence.**

[Code](https://github.com/Atharva12081/GATES) · [Technical report](TECHNICAL_REPORT_V3.md) · [Evidence](../../artifacts/act/canonical/core_evidence.json) · [Local demonstration](../../defense_2026_10_30/LIVE_DEMO/index.html)

## Which measurement should the lab inspect next

A longitudinal neural assay presents two decisions. Which dose-time response should receive the next measurement slot? And is the evidence strong enough to omit a later recording session? GATES-ACT evaluates both inside a single research workflow, with a separate evidence requirement for each.

Across **76 held-out compound groups from three public neural microelectrode-array sources**, its conditional maximum-variance policy retained **97.87% of affected cells in an uncertainty-protected set**. The corresponding figure for a fixed sentinel schedule was **95.41%**, a paired gain of **2.46 percentage points [0.94, 4.08]** at the same observation budget. Hidden-response error was **0.334 NRMSE**, the lowest pooled value among the five tested policies.

The protected set is deliberately broad: its precision was **32.04%**. Retaining a possible effect for review is different from physically measuring it or making a correct positive classification. Directly acquired affected cells accounted for **42.68%** of all affected cells.

The stopping test changed the released system. **Two of three candidate validation stops were unsafe. Automatic STOP is disabled, and physical-session savings are zero.** The supported use is measurement prioritization and review of uncertainty during an offline replay; the software does not control an instrument or terminate a live experiment.

## Follow one assay from observed responses to an action

Each run is a dose-by-time surface. At the current recording day, the policy receives the responses already observed, the required vehicle-control context, and a fixed budget of eligible cells. Future-day responses remain hidden.

The response model predicts the unobserved surface and its uncertainty. The acquisition policy selects the eligible cell with the largest posterior variance per unit cost, then updates its covariance before selecting the next cell in the batch. This prevents the batch from repeatedly selecting mutually redundant measurements.

The output contains the next eligible selections, a reconstructed response surface, the cells whose uncertainty bands still permit a biological effect, and a release action. **COMPLETE** retains the original schedule; **ABSTAIN** flags a group outside the calibrated familiarity boundary for review. A separate stopping gate prevents an apparently informative forecast from authorizing an unsupported early stop.

![GATES-ACT workflow linking eligible observations, conditional acquisition, effect protection and the release gate.](../../artifacts/act/submission_figures/01_system_architecture.png)

*Figure 1. Acquisition and release are separate decisions. The demonstration replays saved measurements and decisions; it does not retrain a model or acquire a new biological response.*

## Compare the same decision under the same budget

Every policy uses the same response model, initial measurements, current-day eligibility, vehicle requirement, batch size and evaluation groups. Only the acquisition rule changes. Compound identities, rather than individual cells or repeated wells, define the biological grouping boundary.

The benchmark contains 17 NTP EPA groups, six Brown groups and 53 EPA Tipping Point groups. Results are averaged across the 76 compound groups. Confidence intervals compare paired group-level results, so the many cells within one compound do not become independent replications.

| Acquisition policy | Protected recall | Protected-set precision | Hidden-response NRMSE | Direct effect capture |
|---|---:|---:|---:|---:|
| Conditional maximum variance | **97.87%** | 32.04% | **0.334** | 42.68% |
| Effect-weighted policy | 97.47% | 31.97% | 0.342 | **44.16%** |
| Maximin | 97.36% | 33.56% | 0.353 | 41.43% |
| Random | 96.20% | **35.96%** | 0.362 | 39.50% |
| Fixed sentinels | 95.41% | 35.44% | 0.348 | 39.09% |

Protected recall asks whether uncertainty retains an affected cell as potentially important. Precision asks how often a retained cell is actually affected. Direct capture asks whether the policy selected an affected cell for measurement. These answer different laboratory questions and should remain separate.

Maximum variance improved protected recall over fixed sentinels by **2.46 points [0.94, 4.08]** and over random acquisition by **1.67 points [0.48, 2.86]**. Its recall differences against maximin and the effect-weighted policy included zero. Its paired NRMSE intervals favored maximum variance against all four comparators, while the effect-weighted policy had the higher pooled direct-capture estimate.

![Five acquisition policies compared on protected recall, reconstruction error and directly measured effects.](../../artifacts/act/submission_figures/02_policy_performance.png)

*Figure 2. One policy does not dominate every objective. Conditional maximum variance has the highest pooled protected recall and lowest error; effect weighting captures more affected cells directly. The table also reports precision, which the recall panel alone cannot convey.*

We adopted the already-frozen maximum-variance baseline after inspecting these external comparisons. No new score was tuned to improve them. This is a retrospective policy-selection benchmark; it is not independent confirmation of a winning algorithm selected before seeing those results. The contribution is the constrained workflow and its auditable decision boundary, rather than a claim to have invented maximum-variance acquisition.

## When the correct output is to keep recording

Early stopping changes the experiment, so reconstruction error alone cannot authorize it. Of three external candidate stops, two failed the frozen safety criteria. The exact one-sided 95% upper bound on unsafe-stop risk was **98.3%**, far above the **5%** release limit.

The released workflow therefore keeps the schedule or abstains. Under the stated binomial validation model, at least **59 independent validation stops with zero failures** would be needed for that upper bound to reach 5%. That is a minimum evidence condition, not a guarantee under arbitrary biological shift.

![The evidence required to authorize stopping and the failed current stopping-risk test.](../../artifacts/act/submission_figures/05_stopping_safety.png)

*Figure 3. The failed stopping test determines the product behavior: zero authorized early stops. Selecting fewer cells from a recorded plate does not remove physical wells or instrument sessions.*

The replay includes both an acquisition success and an unsafe candidate stop. The success illustrates a measurement choice; the failure shows why the release gate exists. Full-cohort comparisons supply the evidence for benefit, while these selected examples explain the mechanism.

## What a reviewer can run today

From the repository root:

```bash
uv sync --frozen --extra dev
uv run python scripts/verify_gates_act_core.py
uv run python defense_2026_10_30/LIVE_DEMO/run_demo.py
```

Open `http://127.0.0.1:8765/defense_2026_10_30/LIVE_DEMO/index.html`. Choose **Acquisition success**, inspect round two, and compare the eligible selections with fixed sentinels. Then choose **Stopping failure** and inspect the outcome after the hidden responses are revealed. The released action remains COMPLETE or ABSTAIN.

The verifier checks frozen source hashes, compound-group counts, complete policy coverage, pooled metrics and the exact stopping-risk bound. The replay reads saved evidence and makes no network requests. The technical report documents the response model, source eligibility, chronology and full comparisons. Public data retain their original attribution and licensing terms.

## What this release establishes

GATES began with a retinal-organoid stopping study: 439 early decisions among 988 organoids, with 25 errors and 12.26% retrospectively estimated observation savings. That historical result concerns a different endpoint and cost definition. It does not establish neural-MEA session savings and is not pooled into this benchmark.

The present release supports an inspectable comparison of measurement priorities under a fixed observation budget. Strong adaptive alternatives remain competitive on recall, positive precision is low, and no eligible independent confirmation has established prospective laboratory value. Separate imaging studies are diagnostic modules; they have no paired MEA outcomes and do not validate a multimodal acquisition claim.

The next decisive test is a frozen policy evaluated on independent assay batches in shadow mode, with selections logged before outcomes are revealed. It should measure directly acquired effects, erroneous decisions, completed assessments and actual instrument use at matched resources. Until that evidence exists, the workflow helps a scientist inspect the next measurement while preserving the full recording schedule.
