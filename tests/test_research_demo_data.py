import pandas as pd
import pytest

from app.research_demo_data import decision_ledger, run_summary


def _rows():
    rows = []
    for day in range(4):
        for rank in range(1, 8):
            direct = rank in (5, 6, 7)
            rows.append(
                {
                    "run_id": "r",
                    "compound_group": "c",
                    "policy": "p",
                    "cell": day * 8 + rank,
                    "truth": 0.5 if (day, rank) == (0, 4) else 0.0,
                    "directly_observed": direct,
                    "effect_call": False,
                    "no_effect_call": direct,
                    "gates": 0.1,
                    "selected_residual": 0.2,
                    "margin": 0.05,
                }
            )
    return pd.DataFrame(rows)


def test_ledger_exposes_budget_decisions_and_abstentions():
    ledger = decision_ledger(_rows(), "r", "p")
    summary = run_summary(ledger)
    assert summary["observed_cells"] == 12
    assert summary["hidden_cells"] == 16
    assert summary["reference_effects"] == 1
    assert summary["abstentions"] == 16
    assert ledger.loc[ledger["reference_effect"], "outcome"].iloc[0] == "deferred true effect"
    assert len(ledger.to_csv(index=False).splitlines()) == 29


def test_ledger_fails_closed_for_missing_run():
    with pytest.raises(ValueError, match="Expected 28 treated response cells"):
        decision_ledger(_rows(), "missing", "p")


def test_hidden_reference_export_can_preserve_only_observed_truth():
    ledger = decision_ledger(_rows(), "r", "p")
    display = ledger[["directly_observed", "truth"]].copy()
    display.loc[~display["directly_observed"], "truth"] = pd.NA
    assert display.loc[display["directly_observed"], "truth"].notna().all()
    assert display.loc[~display["directly_observed"], "truth"].isna().all()
