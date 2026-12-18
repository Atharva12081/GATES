# GATES-ACT adversarial judge Q&A

Answers are written for speech. Artifact paths are repository-relative.

## Scientific validity

### 1. Why did you not obtain independent validation?

We searched public neural-MEA repositories under a protocol frozen before outcomes. None exposed the
required per-well identities, multiple concentrations, at least four repeated post-treatment times,
matched controls, and multiple biological experiments. The correct conclusion is no eligible
independent data found. See `audit/independent_evidence_2026-10-29/INDEPENDENT_EVIDENCE_AUDIT.md`.

### 2. Why should we trust the internal benchmark?

The result is not a random row split. Chemical identities remain grouped, fresh test outcomes are
excluded from model selection, fitting, calibration, and acceptance gates, and comparisons use paired
group-level differences. The benchmark is reproducible, but it remains retrospective evidence. See
`src/gates/act/benchmark_v3.py` and `artifacts/act/canonical/paired_comparisons.csv`.

### 3. Are the 76 groups independently confirmed experiments?

No. They are held-out external groups assembled from public neural-MEA sources. They support external
benchmarking, but the new audit excludes reused EPA/NFA-related data from independent confirmation.
I use the phrase held-out external groups.

### 4. Is 97.87% recall enough when precision is 32.04%?

No single metric is enough. The policy strongly protects effects but produces many false-positive
effect calls under source shift. That is why we show precision beside recall and keep abstention. The
result supports conservative screening, not definitive toxicity classification.

### 5. What biological effect does the 0.40 threshold represent?

It is a frozen assay-response threshold on matched-control normalized response. It is not an
independently validated human-toxicity threshold. External confirmation uses the same threshold only
when normalization is commensurate; otherwise it requires a training-control-derived threshold frozen
before test inspection.

### 6. Could control normalization leak test information?

Matched controls are part of the assay definition, not labels imported from other groups. Leakage would
occur if held-out outcomes influenced thresholds, model fitting, or normalization parameters. The
frozen split excludes test outcomes from those operations. Cross-source control conventions can still
shift the scale, so external transfer requires matched plate-time controls.

### 7. Could compound aliases cross the split?

The loaders bind repeat labels to a compound group and split at compound-group level. The fresh-source
loader also excludes overlapping compound identities. This reduces alias leakage, though provenance
quality still depends on source metadata.

### 8. Did you tune the selected policy on the 76 groups?

No new acquisition score was tuned on those outcomes. The canonical policy adopts the strongest frozen
baseline from development evidence, and the fresh outcomes evaluate it. The selection basis is recorded
in `artifacts/act/canonical/core_evidence.json`.

## Algorithm and baselines

### 9. What is innovative about conditional maximum variance?

The laboratory constraint matters. At each scheduled day, the method requires the vehicle anchor,
scores only currently legal cells, divides uncertainty by measurement cost, and updates covariance
after every chosen cell. That makes a three-cell batch conditionally nonredundant.

### 10. Is this just uncertainty sampling?

It is a structured form of uncertainty sampling. The distinction is conditional batch selection on a
dose-time covariance surface under chronological and control constraints. We do not claim to have
invented active learning. The contribution is its frozen, risk-audited use for this assay decision.

### 11. Why not always measure the highest doses?

High doses can suppress network activity or destroy synchrony while lower doses increase excitability.
Rockley candidate Y shows that pattern. A fixed high-dose design can miss the active window. The
canonical selector chooses uncertainty, not dose rank.

### 12. How much better is it than fixed sentinels?

Across 76 groups, protected recall improves by 2.46 percentage points with a paired 95% bootstrap
interval from 0.94 to 4.08 points. Hidden NRMSE also improves. The comparison uses equal observation
budgets.

### 13. How much better is it than maximin?

The protected-recall difference is 0.51 points and its interval crosses zero. Hidden NRMSE improves by
1.86 hundredths with an interval below zero. I do not claim a resolved recall advantage over maximin.

### 14. Why not use the risk-sensitive policy?

The risk-sensitive variant did not establish a stronger held-out result. Conditional maximum variance
had slightly higher recall and lower NRMSE, although the recall difference was unresolved. The project
adopted the stronger reproducible baseline rather than preserving a more complex method.

### 15. Does the method learn causal dose-response biology?

No. It learns a predictive covariance and response prior from assay surfaces. The output prioritizes
measurements and predicts hidden assay responses. It does not identify a causal mechanism.

### 16. What happens if the uncertainty estimate is wrong?

Selection may become inefficient, and a confident negative decision could become unsafe. We monitor
shift, use held-out calibration, preserve abstention, and require an empirical release gate. The failed
stopping gate demonstrates that uncertainty alone does not authorize automation.

## Stopping, cost, and practice

### 17. Can GATES-ACT stop experiments early?

Not in the released system. Two of three candidate validation stops were unsafe, and the one-sided 95%
upper bound is 98.3%. The release action is COMPLETE or ABSTAIN.

### 18. Why show a stopping model that failed?

Because it defines the safety boundary. The failed result prevents an unjustified cost claim and shows
that the release process can reject a tempting feature.

### 19. Are you genuinely saving laboratory wells?

No verified physical-well saving is claimed. The benchmark observes 16 of 32 computational assay
cells, but the source experiments already measured the full grid. The release manifest records zero
actual session savings.

### 20. Then what does the budget mean?

It is an observation budget: one vehicle plus three treated measurements at each of four scheduled
times. It lets us compare acquisition policies at identical information cost. A prospective plate study
must establish physical cost savings separately.

### 21. What laboratory decision does the system support today?

At a scheduled recording day, it ranks the legal dose conditions and recommends the next treated
measurements after the required vehicle. It also reports uncertainty and can abstain from an automated
interpretation.

### 22. How would a lab integrate it?

The lab provides a plate map, treatment metadata, matched vehicle measurements, and observed MEA
endpoints. The system returns the next dose conditions for the current day plus an audit record. The
present prototype demonstrates that workflow but does not yet control an instrument.

### 23. What if a scheduled well fails QC?

The failed well must remain missing rather than imputed as observed. The model can recompute with the
remaining legal observations, and the release can abstain. Prospective deployment needs a written QC
and replacement rule before operation.

### 24. Does the system support repeated dosing or washout?

Not as an established claim. The benchmark represents dose rank and assay day. Treatment-history,
repeat-dose, and washout protocols require explicit state variables and eligible data.

## External evidence and failure modes

### 25. Does high-dose toxicity invalidate the approach?

It invalidates monotonic high-dose assumptions, not uncertainty-based selection by itself. The model
does not force monotonicity, but transfer to a new assay still requires data that contain the
nonmonotonic regime.

### 26. What exactly does Rockley establish?

It establishes a plausible acute biological failure mode: lower-dose excitation followed by
higher-dose suppression or network disintegration. The public paper lacks the row-level longitudinal
data needed to score GATES-ACT, so it is mechanistic evidence only.

### 27. What can Pavlinek contribute?

The public package supports well-level culture, batch, cell-line, baseline, and fixed-treatment-history
stress tests. It has no multi-concentration drug grid, so it cannot validate dose selection.

### 28. What can Kapucu contribute?

Kapucu supplies stable well linkage across baseline, acute pharmacology, and TTX stages. Each drug has
one fixed concentration at one mature day. It can test acute normalization or species shift, not a
longitudinal multi-dose policy.

## Competition and differentiation

### 29. How does this improve on Three-Pointer?

The systems answer different questions. Three-Pointer reconstructs sparse concentration-response
curves and reports physical-well accounting on its released tasks. GATES-ACT focuses on chronological
dose-time selection with explicit future-visibility and stopping release gates. I make no cross-task
superiority claim.

### 30. Why should GATES-ACT win over a project with clinical data or physical savings?

Judges should prefer GATES-ACT only if they value a tightly auditable experimental-design contribution:
held-out grouped evaluation, legal information flow, matched baselines, explicit failure retention, and
a frozen path to independent falsification. It should not win on claims it has not established.

### 31. What is the single biggest limitation?

No independently eligible prospective dose-time dataset has tested the frozen policy. Everything else
should be interpreted under that boundary.

### 32. What is the next experiment?

Use a public row-level release with stable lab, plate, well, chemical, concentration, time, and vehicle
links; at least four times and two biological experiments per chemical. Freeze the endpoint mapping,
split by lab then plate then chemical, compare all policies at 16 of 32 cells, and apply the existing
success gate once.

