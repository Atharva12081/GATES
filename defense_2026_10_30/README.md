# GATES-ACT final defense package

This directory contains additive, noncanonical defense material created from frozen local artifacts.
It does not alter the submitted writeup, canonical implementation, model parameters, partitions,
thresholds, or evaluation results.

## Present

1. Open `FINAL_DEFENSE_DECK.pptx`.
2. Launch the replay from the repository root:

   ```bash
   uv run python defense_2026_10_30/LIVE_DEMO/run_demo.py
   ```

3. Open the printed local URL. Use **Acquisition success** first, then **Stopping failure** and
   reveal the retained failure.
4. If the browser demo fails, use `LIVE_DEMO/demo_success.png` and
   `LIVE_DEMO/demo_failure.png` as the backup path.

## Verify

```bash
uv run python defense_2026_10_30/LIVE_DEMO/build_demo_data.py
uv run python defense_2026_10_30/verify_package.py
uv run python scripts/verify_gates_act_v3_sources.py
uv run python scripts/audit_gates_act_core.py
uv run python scripts/verify_gates_act_core.py
uv run pytest -q
```

The short package verifier checks the deterministic demo cases, source hashes, headline metrics,
required deliverables, and canonical-file integrity. The repository commands remain the authority for
the scientific evidence.

## Evidence language

- Say **held-out external groups**, not independently confirmed data.
- Say **computational observation budget**, not physical well savings.
- Say **offline evaluation replay**, not live laboratory experiment.
- Say **early stopping disabled**, because two of three candidate validation stops were unsafe.
- Say **no eligible independent confirmation data found**.

