import json
from pathlib import Path

import pandas as pd

from app.act_demo import _selected_matrix, load_core_evidence

ROOT = Path(__file__).resolve().parents[1]


def test_act_core_demo_evidence_loads() -> None:
    traces, decisions, comparisons, evidence = load_core_evidence()
    assert set(traces["policy"]) == {
        "risk_sensitive",
        "max_variance",
        "maximin",
        "random",
        "fixed_sentinel",
    }
    assert decisions["compound_group"].nunique() == 53
    assert len(comparisons) == 12
    assert evidence["canonical_acquisition"] == "cost-aware conditional maximum variance"
    assert not evidence["stopping"]["authorized"]


def test_demo_selection_matrix_matches_trace() -> None:
    traces, _, _, _ = load_core_evidence()
    row = traces.loc[
        (traces["policy"] == "risk_sensitive") & (traces["round"] == 2)
    ].iloc[0]
    matrix = _selected_matrix(row["selected_indices"])
    assert matrix.shape == (8, 4)
    assert int(matrix.sum()) == int(row["selected_cells"])
    assert matrix[:, 2:].sum() == 0


def test_act_v2_summary_matches_primary_decisions() -> None:
    summary = json.loads((ROOT / "artifacts" / "act_v2" / "summary.json").read_text())
    decisions = pd.read_csv(ROOT / "artifacts" / "act_v2" / "neural_decisions.csv")
    act = decisions.loc[decisions["policy"] == "act"]
    assert summary["act_test_decisions"] == {"ABSTAIN": 2, "COMPLETE": 21, "STOP": 5}
    stopped = act.loc[act["decision"] == "STOP"]
    assert stopped["stop_safe"].all()
    assert stopped["compound_effect_missed"].sum() == 0
