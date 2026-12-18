# GATES-ACT final-round improvement report

## Ranked opportunity matrix

Scores use a 1–5 scale. Judging value combines both official rubrics. Lower effort and lower risk are
better.

| Rank | Opportunity | Scientific credibility | Judging value | Effort | Reproducibility risk | Live-defense value | Status |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Evidence-linked replay with explicit legal visibility | 5 | 5 | 2 | 1 | 5 | **Completed** |
| 2 | Correct all cost and validation language | 5 | 5 | 1 | 1 | 5 | **Completed** |
| 3 | New defense deck with exact denominators and failure modes | 5 | 5 | 3 | 1 | 5 | **Completed** |
| 4 | Adversarial Q&A and five-minute speaking path | 5 | 4 | 2 | 1 | 5 | **Completed** |
| 5 | One-command package and integrity verifier | 5 | 4 | 2 | 1 | 3 | **Completed** |
| 6 | Rockley nonmonotonic counterexample in the main narrative | 4 | 4 | 1 | 1 | 4 | **Completed** |
| 7 | Prospective category-A external confirmation experiment | 5 | 5 | 5 | 3 | 2 | **Blocked by data access** |
| 8 | Prospective physical-well allocation study | 5 | 5 | 5 | 3 | 3 | **Future work** |
| 9 | New algorithm search for lower-dose-only effects | 2 | 2 | 5 | 5 | 2 | **Rejected** |
| 10 | Recalibrate thresholds on held-out truth | 1 | 1 | 3 | 5 | 1 | **Prohibited** |

## Ten championship risks

1. **No category-A independent confirmation.** The external audit found no public dataset meeting the frozen per-well, multi-concentration, four-time, matched-control contract.
2. **No physical savings evidence.** The canonical manifest records zero actual session savings. Hiding measured cells in replay does not remove plates, wells, or instrument sessions.
3. **Low effect-call precision.** Group-weighted precision is 32.04%. The policy protects recall by carrying many false-positive effect calls.
4. **Unresolved advantage over strong adaptive baselines.** Recall differences versus maximin and the risk-sensitive policy cross zero. The strongest unambiguous comparisons are against fixed sentinels and random acquisition.
5. **Stopping evidence fails.** Two of three candidate validation stops were unsafe. The exact one-sided 95% upper bound is 98.3%, so the release disables early stopping.
6. **Retrospective replay can be mistaken for prospective operation.** Every demo must label hidden truth, scheduled visibility, and offline evaluation status.
7. **Source shift threatens calibration.** Neural culture, laboratory, batch, and assay protocols differ. The model includes shift signals and abstention, but no eligible independent transfer test has passed.
8. **Nonmonotonic biology defeats simple dose assumptions.** Rockley candidate Y shows lower-dose excitation followed by high-dose suppression or network collapse.
9. **Leakage concerns require a precise answer.** The code groups by compound identity and excludes fresh test outcomes from model selection, fitting, calibration, and acceptance gates. Control normalization still depends on source-specific assay conventions.
10. **The current laboratory action is narrower than the vision.** GATES-ACT prioritizes the next scheduled measurement under a fixed observation budget. It does not yet automate plate layout, eliminate physical wells, or authorize early termination.

## Completed improvements

### 1. Deterministic live replay

**Files:** `LIVE_DEMO/index.html`, `styles.css`, `app.js`, `build_demo_data.py`,
`run_demo.py`, `data.json`, and two backup screenshots.

The generator reads frozen CSV/JSON artifacts and records SHA-256 hashes. The success case uses the
largest positive round-2 protected-recall difference between conditional maximum variance and the
fixed sentinel in the Tipping held-out cohort. The failure case uses the earliest unsafe
maximum-variance STOP candidate in the Brown held-out cohort. Both tie breakers use `run_id`.

The interface separates observed, newly selected, future, and hidden cells. It exposes matched policy
metrics and labels the experience as an offline replay. The release action remains COMPLETE or
ABSTAIN.

### 2. Defense deck

**Files:** `FINAL_DEFENSE_DECK.pptx` and `FINAL_DEFENSE_DECK.pdf`.

The main ten slides cover the problem, algorithm, replay, verified results, release gate, Rockley
counterexample, practical workflow, validation boundary, and contribution. Appendices cover both
rubrics, provenance, paired intervals, stopping evidence, and reproduction.

### 3. Scientific defense documents

**Files:** `FINALIST_SCORE_AUDIT.md`, `JUDGE_QA.md`, `PRESENTATION_SCRIPT.md`, and
`FINAL_READINESS.md`.

These documents give direct answers to weaknesses rather than marketing around them. Every major
metric points to a canonical local artifact or the independent evidence audit.

### 4. Reproducibility and integrity

**Files:** `verify_package.py`, `INTEGRITY_REPORT.md`, and this README.

The verifier rebuilds the demo bundle, checks deterministic cases and headline values, verifies all
source hashes, confirms required deliverables, and compares the five canonical files with their
release-manifest hashes.

## Rejected or blocked work

- **No new model search:** the opportunity audit found only two remaining active run groups above the fixed high-dose design and weak legal identifiability. Searching held-out truth would risk overfitting.
- **No threshold changes:** thresholds and release gates remain frozen.
- **No external-validation claim:** Kapucu and Pavlinek remain partial stress-test sources; Bradley lacks public identifiable replicates; Rockley is mechanistic evidence only.
- **No deployment or submission edits:** the package remains local because the user did not authorize modifying the submitted writeup, public repository, or deployment.

## Why the package is stronger

The new material improves multiple scoring dimensions without changing a scientific result. Judges can
see the decision, inspect the legal information boundary, compare a matched baseline, witness a real
failure, and trace every number to a frozen artifact. This makes the core contribution easier to
understand and harder to dismiss while preserving the evidence boundary.

