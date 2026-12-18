from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RPE_EVIDENCE = ROOT / "artifacts" / "phase2" / "retinal_rpe_final"
FINAL_EVIDENCE = ROOT / "artifacts" / "final"

CASE_ORDER = (
    "Correct early stop",
    "Refusal / full observation",
    "Erroneous early stop",
)


@dataclass(frozen=True)
class EvidenceBundle:
    predictions: pd.DataFrame
    decisions: pd.DataFrame
    frontier: pd.DataFrame
    cases: pd.DataFrame
    summary: dict
    manifest: dict
    source_record: dict


def load_evidence() -> EvidenceBundle:
    """Read the frozen release artifacts. This module performs no model inference or fitting."""
    predictions = pd.read_csv(RPE_EVIDENCE / "predictions_by_time.csv")
    all_decisions = pd.read_csv(RPE_EVIDENCE / "unit_decisions.csv")
    decisions = all_decisions[
        (all_decisions["method"] == "gates_full") & np.isclose(all_decisions["parameter"], 0.05)
    ].copy()
    frontier = pd.read_csv(FINAL_EVIDENCE / "risk_savings_frontier.csv")
    cases = pd.read_csv(FINAL_EVIDENCE / "representative_cases.csv")
    summary = json.loads((FINAL_EVIDENCE / "science_summary.json").read_text())
    manifest = json.loads((FINAL_EVIDENCE / "MANIFEST_V2.json").read_text())
    erratum = json.loads((FINAL_EVIDENCE / "erratum.json").read_text())
    source_record = erratum["source_data"]
    return EvidenceBundle(
        predictions=predictions,
        decisions=decisions,
        frontier=frontier,
        cases=cases,
        summary=summary,
        manifest=manifest,
        source_record=source_record,
    )


def select_case(
    evidence: EvidenceBundle, selection_rule: str
) -> tuple[pd.Series, pd.DataFrame, pd.Series]:
    if selection_rule not in CASE_ORDER:
        raise ValueError(f"Unknown frozen representative case: {selection_rule}")

    case_rows = evidence.cases[evidence.cases["selection_rule"] == selection_rule]
    if len(case_rows) != 1:
        raise ValueError(f"Expected exactly one frozen case for {selection_rule!r}")

    case = case_rows.iloc[0].copy()
    unit_id = str(case["unit_id"])
    trajectory = (
        evidence.predictions[evidence.predictions["unit_id"] == unit_id]
        .sort_values("decision_time")
        .copy()
    )
    decision_rows = evidence.decisions[evidence.decisions["unit_id"] == unit_id]
    if len(decision_rows) != 1 or trajectory.empty:
        raise ValueError(f"Incomplete frozen evidence for {unit_id}")

    return case, trajectory, decision_rows.iloc[0].copy()
