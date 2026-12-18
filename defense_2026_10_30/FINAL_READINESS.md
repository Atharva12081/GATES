# GATES-ACT final readiness

## Presentation order

Use slides 1–10 for the five-minute defense. Keep slides 11–15 open for questions. The speaking
script targets 4 minutes 45 seconds because the organizer publishes an online final defense but no
defense duration; the official demo-video ceiling is five minutes.

1. State the narrow decision: choose the next scheduled neural-assay measurement.
2. Establish the 32-cell grid and fixed 16-cell observation budget.
3. Explain conditional maximum variance in one pass.
4. Show the TCEP acquisition replay and disclose its deterministic selection rule.
5. Give the 76-group headline result and paired comparisons.
6. Show the Domoic Acid stopping failure and the released abstention.
7. Use Rockley only as a nonmonotonic mechanistic warning.
8. State the current laboratory value and the absence of physical-savings evidence.
9. State that no eligible independent confirmation data were found.
10. Close on the frozen next experiment: one independent evaluation, no retuning.

## Launch commands

From the repository root:

```bash
uv run python defense_2026_10_30/LIVE_DEMO/run_demo.py
```

Open `http://127.0.0.1:8765/defense_2026_10_30/LIVE_DEMO/index.html`. The replay is local and makes
no network requests. If the live browser cannot be projected, use `LIVE_DEMO/demo_success.png` and
`LIVE_DEMO/demo_failure.png` on slides 4 and 6.

Before the session, run:

```bash
uv run python defense_2026_10_30/verify_package.py
```

The expected result is `PASS`, written to `PACKAGE_VERIFICATION.json`.

## Numbers to memorize

- 76 held-out external compound groups.
- 97.87% group-weighted protected recall.
- 32.04% effect-call precision.
- 0.334 hidden-response NRMSE.
- +2.46 recall points versus fixed, paired 95% interval +0.94 to +4.08.
- +1.67 recall points versus random, paired 95% interval +0.48 to +2.86.
- 3 candidate validation stops; 2 unsafe.
- 98.3% exact one-sided upper bound on unsafe-stop risk.
- 59 zero-failure validation stops required by the frozen 5% gate.
- 0 actual session savings; early stopping disabled.

## Language guardrails

Say:

- “measurement prioritization under a fixed observation budget”;
- “offline held-out replay”;
- “improved protected recall over fixed and random schedules”;
- “no eligible independent confirmation data found”;
- “COMPLETE or ABSTAIN.”

Do not say:

- “we save half the wells” or “we save instrument sessions”;
- “independently validated”;
- “the model safely stops experiments”;
- “better than all adaptive baselines”;
- “TCEP proves the method works.”

## Demo recovery

- If the page does not load, confirm the server was started from the repository root.
- If the projector crops the page, set browser zoom to 80% and keep the case selector visible.
- For the success path, select **Acquisition success** and round 2.
- For the failure path, select **Stopping failure** and round 2.
- Never reveal a future round before explaining that future cells remain hidden.
- If any metric differs from the deck, stop the demo and use the frozen screenshots.

## Final checks

- Deck opens with 15 slides and speaker notes.
- Main defense fits within 4:45 at a deliberate pace.
- Local replay has both success and failure states.
- `JUDGE_QA.md` contains at least 25 adversarial questions.
- `PACKAGE_VERIFICATION.json` reports `PASS`.
- Canonical release hashes still match `RELEASE_MANIFEST.json`.
- No submission, public repository, deployment, model, threshold, or canonical result was changed.

## Readiness verdict

**GO WITH OPERATIONAL GUARDRAILS.** The defense package is ready if the presenter preserves the
claim boundary: strong held-out measurement-prioritization evidence, unresolved superiority over
strong adaptive baselines, no eligible independent confirmation, no physical-savings evidence, and
no authorized early stopping.
