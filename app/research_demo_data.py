from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DIRECT = ROOT / "artifacts/act/research/direct_discovery"
FALSIFICATION = ROOT / "artifacts/act/research/high_dose_falsification"
OPPORTUNITY = ROOT / "artifacts/act/research/scientific_opportunity"


def load_research_evidence() -> tuple[pd.DataFrame, pd.DataFrame, dict, dict]:
    decisions = pd.read_parquet(DIRECT / "direct_discovery_decisions.parquet")
    metrics = pd.read_csv(DIRECT / "direct_discovery_metrics.csv")
    falsification = json.loads((FALSIFICATION / "high_dose_falsification_summary.json").read_text())
    opportunity = json.loads((OPPORTUNITY / "opportunity_summary.json").read_text())
    return decisions, metrics, falsification, opportunity


def decision_ledger(decisions: pd.DataFrame, run_id: str, policy: str) -> pd.DataFrame:
    frame = decisions.loc[decisions["run_id"].eq(run_id) & decisions["policy"].eq(policy)].copy()
    if len(frame) != 28:
        raise ValueError(f"Expected 28 treated response cells for {run_id!r}/{policy!r}")
    frame["day_index"] = frame["cell"] // 8
    frame["dose_rank"] = frame["cell"] % 8
    frame["reference_effect"] = frame["truth"].abs() >= 0.40
    direct = frame["directly_observed"].astype(bool)
    effect = frame["effect_call"].astype(bool)
    no_effect = frame["no_effect_call"].astype(bool)
    frame["decision"] = np.select(
        [direct & effect, direct & no_effect, ~direct & effect, ~direct & no_effect],
        [
            "OBSERVED EFFECT",
            "OBSERVED NO EFFECT",
            "CONFIRMED EFFECT",
            "NO EFFECT DETECTED",
        ],
        default="NEEDS MORE EVIDENCE",
    )
    frame["outcome"] = np.select(
        [
            direct,
            effect & frame["reference_effect"],
            effect & ~frame["reference_effect"],
            no_effect & ~frame["reference_effect"],
            no_effect & frame["reference_effect"],
            ~effect & ~no_effect & frame["reference_effect"],
        ],
        [
            "direct observation",
            "correct inferred effect",
            "false effect call",
            "correct inferred no-effect",
            "missed effect",
            "deferred true effect",
        ],
        default="deferred non-effect",
    )
    frame["models_same_sign"] = np.where(
        direct,
        np.nan,
        np.sign(frame["gates"]) == np.sign(frame["selected_residual"]),
    )
    frame["model_disagreement"] = np.where(
        direct,
        np.nan,
        (frame["gates"] - frame["selected_residual"]).abs(),
    )
    return frame.sort_values(["day_index", "dose_rank"]).reset_index(drop=True)


def run_summary(ledger: pd.DataFrame) -> dict[str, int | float | str]:
    reference = ledger["reference_effect"].astype(bool)
    effect = ledger["effect_call"].astype(bool)
    decisive = effect | ledger["no_effect_call"].astype(bool)
    correct = (effect & reference) | (ledger["no_effect_call"].astype(bool) & ~reference)
    return {
        "compound_group": str(ledger["compound_group"].iloc[0]),
        "observed_cells": int(ledger["directly_observed"].sum()),
        "hidden_cells": int((~ledger["directly_observed"]).sum()),
        "reference_effects": int(reference.sum()),
        "confirmed_effects": int(effect.sum()),
        "wrong_decisions": int((decisive & ~correct).sum()),
        "abstentions": int((~decisive).sum()),
        "decisive_coverage": float(decisive.mean()),
    }


def baseline_table(metrics: pd.DataFrame, falsification: dict, opportunity: dict) -> pd.DataFrame:
    direct = next(row for row in falsification["aggregate"] if row["policy"] == "direct_only")
    full = next(
        row for row in falsification["aggregate"] if row["policy"] == "gates_agreement_release"
    )
    cmv = metrics.set_index("policy").loc["conditional_max_variance"].to_dict()
    rows = [
        {"method": "Highest-three direct only", **direct, "evidence_role": "falsification"},
        {"method": "Highest-three + GATES", **full, "evidence_role": "falsification"},
        {"method": "Conditional maximum variance", **cmv, "evidence_role": "development baseline"},
    ]
    oracle = opportunity["oracle_upper_bound"]
    rows.append(
        {
            "method": "Truth-informed measurement oracle",
            "confirmed_effect_precision": np.nan,
            "total_discovery_recall": oracle["direct_cell_capture"],
            "protected_recall": np.nan,
            "wrong_decisions": np.nan,
            "decisive_coverage": np.nan,
            "run_group_sensitivity": oracle["run_group_sensitivity"],
            "evidence_role": "unattainable diagnostic ceiling",
        }
    )
    return pd.DataFrame(rows)[
        [
            "method",
            "confirmed_effect_precision",
            "total_discovery_recall",
            "protected_recall",
            "wrong_decisions",
            "decisive_coverage",
            "run_group_sensitivity",
            "evidence_role",
        ]
    ]
