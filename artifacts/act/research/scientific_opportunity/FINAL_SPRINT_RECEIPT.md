# GATES-ACT final scientific sprint receipt

## Recommendation

No new independently validated algorithmic advance was found. The opportunity audit shows that the
remaining compound-discovery ceiling above fixed high dose is too small and not identifiable from
legal observations to justify another method search. The canonical system remains unchanged.

The strongest working demonstration is the isolated Streamlit decision audit at
`app/gates_act_research_demo.py`. It uses saved out-of-fold outputs only and exposes observed/hidden
cells, predictions, agreement, release margins, decisions, errors, deferrals, abstentions, matched
baselines, oracle ceilings and artifact hashes.

## Opportunity audit

- Population: 99 exposed compound groups, 106 run groups, 83 active run groups, 509 effect cells.
- Fixed high dose misses two active run groups: thiacloprid and piperonyl butoxide.
- Both are single rank-4 effects; both are lower-dose-only and transient, with piperonyl butoxide
  also delayed under the frozen definition.
- Legal identification among 25 high-dose-negative groups is weak: observed-score AUROC/AP
  0.435/0.127; saved out-of-fold agreement AUROC/AP 0.217/0.075.
- Truth-informed oracle: 100% active-group sensitivity (+2 groups, +2.41 points) and 87.62% direct
  cell capture. The larger cell-level ceiling mostly maps additional effects in already-active runs.
- Prespecified outcome: `STOP_ALGORITHMIC_SEARCH`.

## Evidence boundaries

- Canonical independent evidence: conditional maximum variance on 76 external groups; stopping
  disabled; zero claimed physical-session savings.
- Exploratory development evidence: fixed high dose, falsification, opportunity audit and demo.
- Independent confirmation pending: HESI or BrainSphere data must pass
  `protocols/gates_act_external_confirmation_bundle.md` before outcomes are inspected.

## Launch

```bash
uv run python scripts/run_gates_act_opportunity_audit.py
uv run python scripts/audit_gates_act_opportunity.py
uv run streamlit run app/gates_act_research_demo.py
```

## Verification

```bash
uv run ruff check src scripts tests app
uv run pytest -q
uv run python scripts/verify_gates_act_v3_sources.py
uv run python scripts/audit_gates_act_core.py
uv run python scripts/verify_gates_act_core.py
```
