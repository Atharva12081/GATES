# GATES-ACT finalist score audit

**Assessment date:** 2026-10-29  
**Status:** internal evidence-based assessment, not a predicted judge score

The two official pages use different rubrics. The [Kaggle page](https://www.kaggle.com/competitions/ai-4-s-open-innovation-artificial-intelligence-for-life-scien/overview/submission-requirements)
weights problem impact 30%, technical approach 30%, results 20%, reproducibility 10%, and
presentation 10%. The [organizer page](https://www.aicompetition-pz.com/topic_detail/26) weights
technical innovation 30%, implementation and effectiveness 25%, practical value 20%, solution
completeness 15%, and interpretability and trustworthiness 10%. The organizer confirms an online
final presentation and defense through 2026-10-30, but does not publish a defense duration. Both pages
state that the required demo video may run no longer than five minutes.

## Kaggle rubric

| Dimension | Weight | Internal assessment | Evidence-backed rationale | Strongest correction |
|---|---:|---:|---|---|
| Problem importance and impact | 30 | **26** | Neural MEA experiments face a real dose-time allocation problem. The tool supports a concrete next-measurement decision. Prospective laboratory value remains unverified. | Lead with the experimental decision, not model architecture. State the cost unit exactly. |
| Technical approach and innovation | 30 | **25** | Conditional maximum variance updates covariance within a batch, respects chronological visibility, and includes fail-closed release logic. Recall gains over maximin and the risk-sensitive rule remain statistically unresolved. | Demonstrate why the selected cells differ from fixed sentinels and high-dose-only schedules. |
| Results and validation | 20 | **15** | The frozen policy was evaluated on 76 held-out external compound groups and beats fixed sentinels and random acquisition on protected recall. No category-A independent confirmation dataset exists. Precision is 32.04%. | Put denominators, uncertainty intervals, failed stopping evidence, and the independent-evidence boundary on the main slides. |
| Reproducibility and implementation | 10 | **9** | Frozen hashes, public data paths, verification scripts, tests, and a local app exist. The full reproduction path is longer than the live defense allows. | Supply a one-command package verifier and a short, read-only demo path. |
| Presentation quality | 10 | **9** | The new deck and replay show the workflow, one success, and one retained failure. The five-minute core has a static backup. | Rehearse the 4:45 core and keep appendices for questions. |
| **Total** | **100** | **84** | Internal midpoint only. It must not be presented as an expected official score. | |

### Kaggle strength, vulnerability, correction

- **Strongest advantage:** the project makes an actionable experimental-design decision with an explicit uncertainty and abstention policy.
- **Biggest vulnerability:** no independently eligible longitudinal dose-time dataset validates the frozen confirmation claim.
- **Highest-value correction:** make the distinction between held-out external benchmarking and independent confirmation impossible to miss.

## Organizer rubric

| Dimension | Weight | Internal assessment | Evidence-backed rationale | Strongest correction |
|---|---:|---:|---|---|
| Technical innovation | 30 | **25** | The selector maximizes conditional posterior variance per cost while conditioning after each chosen cell. It adds chronological feasibility and release gating to adaptive neural-assay measurement. | Use the dose-time replay to explain the marginal information calculation in plain language. |
| Implementation and effectiveness | 25 | **21** | The system runs locally, exposes measurement choices, compares matched baselines, and reproduces frozen metrics. Automatic stopping remains unauthorized. | Demo the released COMPLETE/ABSTAIN action rather than the rejected candidate STOP. |
| Practical value | 20 | **16** | A laboratory can use the output to choose which dose-time response to measure next. Physical well and session savings remain hypothetical. | Describe the current value as prioritization under a fixed measurement budget. |
| Solution completeness | 15 | **14** | Code, report, evidence artifacts, provenance, tests, app, and defense materials form a closed audit path. Independent confirmation is the major missing scientific component. | Present the frozen external-confirmation protocol as the next experiment, not as completed work. |
| Interpretability and trustworthiness | 10 | **9** | Observed and hidden cells, uncertainty, abstention, grouping, failure cases, and source hashes are visible. Precision is low and stopping failed. | Show the failure before judges ask for it. Explain why fail-closed behavior protects the lab. |
| **Total** | **100** | **85** | Internal midpoint only. The organizer may apply qualitative judgment differently. | |

### Organizer strength, vulnerability, correction

- **Strongest advantage:** the project combines a working scientific workflow with unusually explicit risk and evidence boundaries.
- **Biggest vulnerability:** the practical claim stops at retrospective observation prioritization, not verified physical resource reduction.
- **Highest-value correction:** center the live workflow and state the exact laboratory action supported today.

## Improvements that score across both rubrics

| Improvement | Kaggle dimensions | Organizer dimensions |
|---|---|---|
| Evidence-linked replay with success and retained failure | Results, presentation, reproducibility | Effectiveness, completeness, trustworthiness |
| Exact denominator and cost-language corrections | Impact, validation | Practical value, trustworthiness |
| Conditional-variance visual explanation | Technical approach, presentation | Innovation, interpretability |
| Frozen hashes and one-command verifier | Reproducibility | Completeness, trustworthiness |
| Independent-evidence boundary and prospective protocol | Validation, impact | Practical value, completeness, trustworthiness |

## Competitive position

Kaggle lists GATES in 18th place after the preliminary review with 84.17 points. Three-Pointer ranks
first at 90.83. The current Three-Pointer repository reports broad multi-axis evidence, physical-well
accounting, a polished browser workbench, and clinical-linkage analyses. The local parity receipt
reproduced its repository-internal verifier at commit
`6c5007237cf29031cb670ef952ec2974c5f3235e`, but the tasks and cost units are not directly comparable.
GitHub showed no later commits as of this assessment.

GATES-ACT should differentiate through a narrower claim that judges can audit end to end:

- chronological dose-time measurement selection rather than sparse curve reconstruction;
- explicit observed-versus-hidden visibility;
- conservative effect protection with transparent low precision;
- a release gate that disables unsafe stopping;
- an external-confirmation protocol frozen before eligible outcomes exist.

Copying Three-Pointer's broad clinical narrative would weaken scientific credibility. The winning
defense strategy is to make GATES-ACT's smaller, testable contribution exceptionally clear.

