# AI4S prizewinner comparison and GATES revision

**Review date:** 29 November 2026. **Purpose:** learn from the actual awarded entries and revise GATES using its existing evidence.

## Verified award identities and scope

The [official Kaggle winners page](https://www.kaggle.com/competitions/ai-4-s-open-innovation-artificial-intelligence-for-life-scien/hackathon-winners) lists:

| Award | Entry | Primary source inspected |
|---|---|---|
| First Prize | More screening decisions from fewer measurements, Three-Pointer / AnchorBoost | [Kaggle writeup](https://www.kaggle.com/competitions/ai-4-s-open-innovation-artificial-intelligence-for-life-scien/writeups/more-screening-decisions-from-fewer-measurements), [deadline-era report](https://github.com/logxio/ooc-evaluation-audit/blob/v1.1.0/technical_report.md), [release v1.1.0](https://github.com/logxio/ooc-evaluation-audit/releases/tag/v1.1.0), README and `three_point.py` entry point |
| Second Prize | Orgalyst | [Kaggle writeup](https://www.kaggle.com/competitions/ai-4-s-open-innovation-artificial-intelligence-for-life-scien/writeups/orgalyst-a-conversational-analysis-system-for-org), [English report](https://storage.googleapis.com/kaggle-forum-message-attachments/3526047/51372/technical_report_en.pdf), public README |
| Third Prize | Hodgkin's Razor | [Kaggle writeup](https://www.kaggle.com/competitions/ai-4-s-open-innovation-artificial-intelligence-for-life-scien/writeups/hodgkins-razor), [technical report](https://github.com/Marc-Dvci/Hodgkin-s-Razor/blob/b42736583412a23090f61925e2e4f7b8777c5460/docs/TECHNICAL_REPORT.md) |

These are the awarded projects, not merely popular submissions or our earlier shortlist. Their numerical results below are author-reported, checked against their reports; their training runs were not independently reproduced in this review. We have no judges' deliberations or individual scoring explanations. The comparison identifies visible strengths and gaps; it cannot establish the causal reason for an award.

The current AnchorBoost README contains a broader October 25 scoreboard than its deadline-era release. This review relies on the core result recorded in v1.1.0, published October 9, before the October 10 deadline. Hodgkin's Razor's retrieved report history points to October 4. Orgalyst's downloaded English PDF is dated September 17 internally and has September 18 creation metadata. These dates establish accessible artifacts, not proof of exactly which files each judge read.

## What the winners make easy to assess

### First Prize turns a forecast into an accounted decision

AnchorBoost begins with the laboratory decision: report activity, measure one additional concentration, or finish the series. Its main table carries the outcomes together. On 965 sparse designs, the reported loop makes 925 calls with 69 wrong from 12,119 exposure wells; the calibrated measured-only rule makes 818 with 75 wrong from 13,503 wells. The incremental comparison is 107 more reports and 10.2% fewer exposure wells. The larger 56.8% saving is relative to complete measurement, a different comparator.

The report then strengthens the decision through equal-cost and equal-error comparisons, grouped uncertainty, strong forecasting baselines, new-plate/date tests and a custodian-separated published liver-chip replay. Its deployed entry point accepts a named plate-table format and exports forecasts, requested concentrations and a locked record. A reader can connect a number to an action and an output file.

The study remains retrospective. Exposure-well accounting excludes vehicle controls, failures and overhead, and the report names prospective measurement as the next step. Its liver-chip test uses digitized published means, not a newly run wet-lab trial. The lesson is precise accounting and a credible comparison, not permission to copy its savings claim into GATES.

### Second Prize completes an everyday workflow

Orgalyst starts with a bench scientist's request and ends with a report that can be attached to a laboratory record. The deterministic toolkit performs segmentation, counting, morphology, QC and statistics; the assistant chooses tools and explains their outputs. Both the architecture diagram and a worked image journey show how the parts connect.

Reported evidence covers the whole chain: organ-specific segmentation, calibrated counting, expert-area agreement, QC diagnostics and twelve end-to-end tasks. Brain segmentation AP50 is reported as 0.967, expert-area Spearman correlation as 0.963, and the revised agent benchmark as 12/12 tasks. Model benchmarks and agent task success answer different questions, which the report distinguishes.

It also records weak pancreatic-cancer segmentation, poor cross-organ transfer, low QC recall and an assistant that attempted an unauthorized measurement workaround. Its paid assistant path has a deterministic command-line fallback. Importantly, it reports no organ-on-chip time-series data. Therefore, lack of direct chip data alone does not explain GATES' non-win; a useful and demonstrated workflow can still matter.

The PDF was visually inspected at the system-architecture and worked-image page. The diagram distinguishes the optional assistant from the deterministic measurement pipeline. Some tables in the extracted report extend awkwardly across pages, and the live writeup contains unresolved inline image placeholders. The winners are not flawless templates: reproduce the evidence structure, not every formatting choice.

### Third Prize makes a narrow scientific claim testable

Hodgkin's Razor maps a neural recording pair to mechanism hypotheses and an explicit refusal. A primary blind comparison reports NMDA-reading AUROC 0.86 [0.74, 0.96] on 29 treated and 23 matched untreated preparations, compared with 0.49 for the published estimator. Removing pairing weakens the result. The controls make the claimed contribution interpretable.

The report distinguishes that ranking success from exact mechanism identification, which fails: NMDA is top-ranked in only 2/29 treated preparations, and no presence probability reaches 0.5. Chip validation also retains a failed prediction. The static interface exposes the blind comparison and a chip planner, and the CPU evidence path is separate from GPU rebuilding.

The lesson is not to hide failure. A failed ambitious endpoint can coexist with a clearly demonstrated narrower result, provided the abstract, controls, interface and claim all refer to the same supported task.

## Where GATES differed

The [submitted GATES page](https://www.kaggle.com/competitions/ai-4-s-open-innovation-artificial-intelligence-for-life-scien/writeups/new-writeup-1791243052525) leads with selective stopping on retinal organoids. The later GATES-ACT audit supports a different released action: conditional measurement prioritization with stopping disabled. These are separate evidence regimes and cannot be merged into one headline.

| Dimension | Visible winner pattern | GATES finding | Revision applied |
|---|---|---|---|
| Decision | A concrete report, measurement request or mechanism output | Broad opening about experimental AI; stopping dominates the original title | Begin with the current-day measurement decision and released actions |
| Benefit | Compare useful outputs, error and resources together | Original operating-point table changes coverage and savings across methods | Show the matched five-policy benchmark with recall, precision, NRMSE and direct capture |
| Comparator | A credible alternative for the same task | Maximum variance is itself the strongest surviving baseline | State that it was adopted after comparison; do not claim a novel universally superior selector |
| Validation | Explicit controls, grouping and source boundaries | 76 external groups; independent prospective confirmation still absent | Name the sources, groups, paired uncertainty and post-selection boundary |
| Operational cost | Define exactly what was counted | Fewer replay cells do not eliminate a recorded plate or session | State zero physical-session savings beside the main result |
| Product boundary | The failure changes what the software returns | Two unsafe outcomes among three candidate stops | Keep COMPLETE/ABSTAIN and disabled STOP in the main narrative |
| Demonstration | A visible input-to-output journey | Useful local success/failure replay exists, but is not prominent on the submitted page | Add exact launch and inspection steps; identify the replay as frozen evidence |
| Access | Public code, report and demonstration | Embedded YouTube video is unavailable today | Record the access defect and require an accessible replacement before any future submission |

The local October score audit records a preliminary rank of 18 and 84.17 points. That is a historical local record, not a verified final judge ranking or an explanation of the award decision. It should not be converted into a claim that wording alone caused the outcome.

## What improved writing cannot resolve

1. **Stopping safety:** two unsafe candidate stops out of three cannot support automatic termination. The 98.3% upper risk bound determines the release behavior.
2. **Unresolved strong-baseline recall:** intervals against maximin and the effect-weighted policy cross zero. Their methods also trade precision and direct capture differently.
3. **Positive-call precision:** 97.87% protected recall accompanies 32.04% precision. It is not 97.87% accuracy or direct discovery.
4. **Physical savings:** no session is authorized for omission. An offline budget and a wet-lab resource account are different quantities.
5. **Independent confirmation:** external policy selection is not prospective confirmation of an untouched selected policy. Fresh eligible groups and a recorded resource account are needed for that claim.

These are priorities for a future validation program, not results created by this editorial revision. No new model, threshold, dataset or outcome experiment was added.

## Exact changes to the writeup

The revised manuscript is [GATES ACT Choose the next neural assay measurement](../../docs/act/KAGGLE_WRITEUP.md).

- Reposition as a Tool & Platform research workflow, rather than imply operational autonomous stopping.
- Put the user action and measurable result before model architecture.
- Include all five policies and all four operational metrics, with the weak precision and stronger alternatives visible.
- Explain conditional acquisition in one paragraph, with one workflow figure.
- Give the failed stopping test its own figure and the released action it implies.
- Use the success and failure replay as an inspection path, with a one-command evidence check.
- Keep the original retinal result in a short historical paragraph, with its endpoint and cost boundary intact.
- Move the comparison with winners, retrospective assessment and publishing-access issues into this review, outside the scientific narrative.

The original local submission text is preserved in `sources/gates_original_local_writeup.md`. The new text is explicitly dated as a post-competition revision. The closed competition's published record was not edited, and the revision does not represent what judges originally received.

## A reusable submission pattern

For the next entry, use this order: name the user's decision; show one input-to-output case; report benefit against a credible baseline at matched resources; state the independent unit and information boundary; show a failure that changes the action; provide a short reproduction and fallback. A novel method helps only if the comparison demonstrates value for that decision.

Before submission, have another reader locate the input, output, baseline, denominator, uncertainty, resource unit and evidence boundary without opening the report. Then test every video, report, notebook and demo link without private access. This is a review exercise, not a claim that it guarantees an award.

## Evidence and inspection record

- Read all three public winning writeups and the original public GATES entry.
- Read AnchorBoost's deadline-era technical report, public README, release metadata and the input/output contract in its `three_point.py` entry point.
- Read Orgalyst's English technical report, README, result tables, limitations and reproduction path; rendered and inspected the architecture/worked-image page.
- Read Hodgkin's Razor's technical report, evaluation chronology, primary/control tables, limitations and reproduction path.
- Sampled AnchorBoost's public demo at 2:29 and 4:29. Captions were unavailable, so no complete audio/transcript review is claimed.
- Confirmed that GATES' embedded video is unavailable today. This does not establish its status during judging. The public demo endpoint responded HTTP 200; that alone is not a full functional test.
- Ran GATES' existing independent core verifier successfully: source hashes, 76-group metrics and disabled stopping reproduced.
- Kept model outputs, thresholds, source data and canonical result files unchanged. The winner results were not independently retrained.
