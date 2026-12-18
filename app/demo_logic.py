from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class DecisionState:
    action: str
    tone: str
    explanation: str
    prediction: str
    confidence: float
    familiarity_score: float
    familiarity_threshold: float
    familiarity_status: str
    observations_saved: float | None
    reveal_ground_truth: bool
    is_error: bool


def endpoint_label(value: int | float | bool) -> str:
    return "RPE+" if int(value) == 1 else "RPE−"


def decision_state(
    selection_rule: str,
    current_time: float,
    current: pd.Series,
    decision: pd.Series,
) -> DecisionState:
    terminal_time = float(decision["terminal_time"])
    terminal = current_time >= terminal_time

    if not terminal:
        action = "CONTINUE"
        tone = "continue"
        explanation = "Evidence is not yet sufficient for early stopping."
        score = float(current["ood_score"])
        threshold = float(current["ood_threshold"])
        savings = None
    elif str(decision["decision"]) == "STOP":
        action = "STOP"
        tone = "stop"
        explanation = "Calibrated evidence passes the frozen stopping rule."
        score = float(decision["ood_score"])
        threshold = float(decision["ood_threshold"])
        savings = float(decision["saved_fraction"])
    else:
        action = "ABSTAIN"
        tone = "abstain"
        explanation = (
            "Trajectory exceeds the frozen familiarity boundary. Early automation is disabled."
        )
        score = float(decision["ood_score"])
        threshold = float(decision["ood_threshold"])
        savings = float(decision["saved_fraction"])

    confidence = max(float(current["probability"]), 1 - float(current["probability"]))
    is_error = terminal and selection_rule == "Erroneous early stop"
    if is_error:
        explanation = (
            "The frozen stopping rule passed, but the endpoint reveal shows a retained error."
        )

    # Reveal the retained failure at its terminal STOP so the interface can identify the error.
    # All other endpoints remain blinded until the actual 72 h endpoint.
    reveal_ground_truth = current_time >= 72 or is_error
    return DecisionState(
        action=action,
        tone=tone,
        explanation=explanation,
        prediction=endpoint_label(float(current["probability"]) >= 0.5),
        confidence=confidence,
        familiarity_score=score,
        familiarity_threshold=threshold,
        familiarity_status="INSIDE BOUNDARY" if score <= threshold else "OUTSIDE BOUNDARY",
        observations_saved=savings,
        reveal_ground_truth=reveal_ground_truth,
        is_error=is_error,
    )


def case_story(selection_rule: str) -> str:
    return {
        "Correct early stop": (
            "GATES continues despite early confidence, then stops once the complete frozen "
            "rule passes."
        ),
        "Refusal / full observation": (
            "GATES refuses early automation when the trajectory crosses the familiarity boundary."
        ),
        "Erroneous early stop": "An actual held-out error retained in the evidence record.",
    }[selection_rule]
