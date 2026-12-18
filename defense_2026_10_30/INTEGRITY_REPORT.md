# Initial and final integrity report

## Initial repository state

- **Captured:** 2026-10-29 before creating `defense_2026_10_30/`
- **HEAD:** `1f1d39a6d98d725a042a031f8a75bd7276666d13`
- **Branch:** `main`
- **Worktree:** already dirty before this task
- **Tracked modifications present at start:** `.gitignore`, `README.md`, `app/streamlit_app.py`,
  `docs/final/report.css`, `justfile`, `pyproject.toml`, and `uv.lock`
- **Major untracked areas present at start:** `.codex-build/`, `.playwright-cli/`, `app/` additions,
  `artifacts/act*`, `audit/`, neural-MEA research data, `docs/act/`, `output/`, GATES-ACT protocols,
  scripts, source modules, tests, and `vercel_site/`

No pre-existing changes were reverted, overwritten, staged, committed, pushed, or deployed.

## Canonical hashes at task start

| Canonical file | Manifest SHA-256 | Actual start SHA-256 | Match |
|---|---|---|---|
| `output/pdf/GATES_ACT_Technical_Report.pdf` | `80f20713cda158a46641ec16d4a9642b76ef1d674a38501cfb795249252f81c2` | same | yes |
| `output/presentation/GATES_ACT_Five_Minute_Defense.pptx` | `f92bd06843fff1c5a0495a2078c508a4a7dd99b0a89d1212ec7679fdc2a39cc5` | same | yes |
| `docs/act/DEFENSE_QA.md` | `2d0131840e31bb98754d2da605249e3894ba98e8d5ad76cc432feeb9cd4324c2` | same | yes |
| `app/streamlit_app.py` | `b2cca5dcc527a993f1892e672795091900ea7d609bba2e37f53477998e185cc9` | same | yes |
| `artifacts/act/canonical/core_evidence.json` | `a81ad40bc43342170d39b57b84699ce6375f4b11ae71f6484c68aa49288c54e3` | same | yes |

## Permitted additions

All task-created files live under `defense_2026_10_30/`. The demo reads frozen source artifacts and
records their hashes. It performs no inference, fitting, calibration, or threshold selection.

## Final integrity

Final package verification completed on 2026-10-29 and wrote
`defense_2026_10_30/PACKAGE_VERIFICATION.json` with status `PASS`.

| Canonical file | Actual final SHA-256 | Match to manifest |
|---|---|---|
| `output/pdf/GATES_ACT_Technical_Report.pdf` | `80f20713cda158a46641ec16d4a9642b76ef1d674a38501cfb795249252f81c2` | yes |
| `output/presentation/GATES_ACT_Five_Minute_Defense.pptx` | `f92bd06843fff1c5a0495a2078c508a4a7dd99b0a89d1212ec7679fdc2a39cc5` | yes |
| `docs/act/DEFENSE_QA.md` | `2d0131840e31bb98754d2da605249e3894ba98e8d5ad76cc432feeb9cd4324c2` | yes |
| `app/streamlit_app.py` | `b2cca5dcc527a993f1892e672795091900ea7d609bba2e37f53477998e185cc9` | yes |
| `artifacts/act/canonical/core_evidence.json` | `a81ad40bc43342170d39b57b84699ce6375f4b11ae71f6484c68aa49288c54e3` | yes |

Verification evidence:

- `uv run pytest -q`: 86 tests passed.
- `verify_gates_act_v3_sources.py`: all four frozen source archives verified.
- `verify_gates_act_core.py`: core evidence independently verified; stopping remains disabled.
- `audit_gates_act_vision.py`: status `PASS` with the stated independence boundary.
- Package Python: `ruff format --check` and `ruff check` passed.
- Package JavaScript: Node syntax checks passed.
- Deck finalizer: 15 slides, editable charts on slides 5 and 13, 15 speaker-note pages, and first-party import passed. Receipt copied to `DECK_VALIDATION.json`.
- Browser audit: zero WCAG A/AA violations. One automated contrast check remained incomplete because the background is a CSS gradient; no failing node was reported.

The repository-wide `ruff check .` is not green because the pre-existing untracked competitor clone
under `.codex-build/ooc-evaluation-audit/` contains 4,466 lint findings. The scoped package lint is
green, and no competitor-clone file was edited.

No submission, public repository, deployment, model, threshold, canonical result, or canonical
artifact was changed. All new durable files are contained in `defense_2026_10_30/`.

