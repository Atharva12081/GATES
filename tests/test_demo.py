from __future__ import annotations

import pandas as pd
import pytest

from app.demo_charts import trajectory_figure
from app.demo_data import CASE_ORDER, load_evidence, select_case
from app.demo_logic import decision_state, endpoint_label
from app.terminal_component import build_terminal_html, build_terminal_payload


@pytest.fixture(scope="module")
def evidence():
    return load_evidence()


@pytest.mark.parametrize(
    ("selection_rule", "unit_id", "terminal_action", "terminal_time"),
    [
        ("Correct early stop", "E001|A006", "STOP", 48.0),
        ("Refusal / full observation", "E002|E002", "ABSTAIN", 72.0),
        ("Erroneous early stop", "E009|E001", "STOP", 12.0),
    ],
)
def test_frozen_representative_cases(
    evidence, selection_rule, unit_id, terminal_action, terminal_time
):
    case, trajectory, decision = select_case(evidence, selection_rule)
    assert case["unit_id"] == unit_id
    assert decision["decision"] == terminal_action
    assert float(decision["terminal_time"]) == terminal_time
    assert trajectory["decision_time"].tolist() == [12.0, 24.0, 36.0, 48.0, 60.0, 72.0]


@pytest.mark.parametrize("selection_rule", CASE_ORDER)
def test_decision_at_every_candidate_time_matches_frozen_terminal(evidence, selection_rule):
    _, trajectory, decision = select_case(evidence, selection_rule)
    terminal_time = float(decision["terminal_time"])
    for _, current in trajectory.iterrows():
        current_time = float(current["decision_time"])
        state = decision_state(selection_rule, current_time, current, decision)
        expected = "CONTINUE" if current_time < terminal_time else str(decision["decision"])
        assert state.action == expected


def test_ground_truth_reveal_is_blinded_except_retained_failure(evidence):
    _, success_trajectory, success_decision = select_case(evidence, "Correct early stop")
    success_at_stop = success_trajectory[success_trajectory["decision_time"] == 48].iloc[0]
    assert not decision_state(
        "Correct early stop", 48, success_at_stop, success_decision
    ).reveal_ground_truth

    _, failure_trajectory, failure_decision = select_case(evidence, "Erroneous early stop")
    failure_at_stop = failure_trajectory.iloc[0]
    failure_state = decision_state("Erroneous early stop", 12, failure_at_stop, failure_decision)
    assert failure_state.reveal_ground_truth
    assert failure_state.prediction != endpoint_label(failure_decision["endpoint"])
    assert failure_state.is_error


def test_refusal_uses_frozen_terminal_familiarity_record(evidence):
    _, trajectory, decision = select_case(evidence, "Refusal / full observation")
    state = decision_state("Refusal / full observation", 72, trajectory.iloc[-1], decision)
    assert state.action == "ABSTAIN"
    assert state.familiarity_score > state.familiarity_threshold
    assert state.familiarity_status == "OUTSIDE BOUNDARY"


def test_case_selection_does_not_mutate_loaded_evidence(evidence):
    before = pd.util.hash_pandas_object(evidence.predictions, index=True).sum()
    for selection_rule in CASE_ORDER:
        select_case(evidence, selection_rule)
    after = pd.util.hash_pandas_object(evidence.predictions, index=True).sum()
    assert before == after


def test_trajectory_veil_never_draws_future_predictions(evidence):
    _, trajectory, _ = select_case(evidence, "Correct early stop")
    figure = trajectory_figure(trajectory, 24, "CONTINUE", "continue", emphasize_new=True)

    prediction_trace = figure.data[1]
    assert list(prediction_trace.x) == [12.0, 24.0]
    assert list(prediction_trace.y) == pytest.approx(
        trajectory.loc[trajectory["decision_time"] <= 24, "probability"].tolist()
    )
    assert any(annotation.text == "NOT YET OBSERVED" for annotation in figure.layout.annotations)
    assert any(shape.type == "rect" and shape.x0 == 24 for shape in figure.layout.shapes)

    endpoint_figure = trajectory_figure(trajectory, 72, "STOP", "stop")
    assert not any(shape.type == "rect" for shape in endpoint_figure.layout.shapes)


def test_terminal_payload_is_derived_from_frozen_evidence(evidence):
    payload = build_terminal_payload(evidence)

    assert payload["headline"] == {
        "eesr": pytest.approx(evidence.summary["headline"]["eesr"]),
        "coverage": pytest.approx(evidence.summary["headline"]["coverage"]),
        "savings": pytest.approx(evidence.summary["headline"]["observation_savings"]),
        "units": int(evidence.summary["headline"]["test_units"]),
        "experiments": evidence.decisions["group_id"].nunique(),
    }
    for payload_case, selection_rule in zip(payload["cases"], CASE_ORDER, strict=True):
        _, trajectory, decision = select_case(evidence, selection_rule)
        assert [frame["time"] for frame in payload_case["frames"]] == [
            12.0,
            24.0,
            36.0,
            48.0,
            60.0,
            72.0,
        ]
        assert [frame["probability"] for frame in payload_case["frames"]] == pytest.approx(
            trajectory["probability"].tolist()
        )
        assert payload_case["terminalTime"] == pytest.approx(decision["terminal_time"])
        assert payload_case["decision"] == decision["decision"]


def test_terminal_is_local_and_labels_animation_as_visual_only(evidence):
    terminal = build_terminal_html(evidence)

    assert "requestAnimationFrame" in terminal
    assert "NO SYNTHETIC MEASUREMENTS" in terminal
    assert "https://" not in terminal
    assert "linear-gradient" not in terminal
    assert "__GATES_PAYLOAD__" not in terminal
