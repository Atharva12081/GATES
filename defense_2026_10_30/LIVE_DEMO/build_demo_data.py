#!/usr/bin/env python3
"""Build a deterministic, read-only defense bundle from frozen GATES-ACT artifacts."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_name("data.json")

CORE = ROOT / "artifacts/act/canonical/core_evidence.json"
POLICY = ROOT / "artifacts/act/canonical/policy_summary.csv"
PAIRED = ROOT / "artifacts/act/canonical/paired_comparisons.csv"
TIPPING_TRACES = ROOT / "artifacts/act_v3/tipping_fresh_traces.csv"
TIPPING_DECISIONS = ROOT / "artifacts/act_v3/tipping_fresh_decisions.csv"
BROWN_TRACES = ROOT / "artifacts/act_v3/brown_fresh_traces.csv"
BROWN_DECISIONS = ROOT / "artifacts/act_v3/brown_fresh_decisions.csv"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def number(value: str) -> int | float | str | bool:
    text = value.strip()
    if text.lower() in {"true", "false"}:
        return text.lower() == "true"
    try:
        parsed = float(text)
    except ValueError:
        return text
    return int(parsed) if parsed.is_integer() else parsed


def clean(row: dict[str, str], fields: tuple[str, ...]) -> dict[str, object]:
    return {field: number(row[field]) for field in fields}


TRACE_FIELDS = (
    "run_id",
    "compound",
    "policy",
    "round",
    "div",
    "selected_cells",
    "selected_indices",
    "uncertainty",
    "effect_recall",
    "effect_precision",
    "nrmse",
    "missed_effect_cells",
    "max_effect_upper",
    "risk_score",
)


def choose_success(traces: list[dict[str, str]]) -> str:
    """Largest round-2 recall gain over fixed sentinel, ties by run id."""
    round_two = [row for row in traces if row["round"] == "2"]
    by_key = {(row["run_id"], row["policy"]): row for row in round_two}
    candidates: list[tuple[float, str]] = []
    for run_id, policy in sorted(by_key):
        if policy != "max_variance" or (run_id, "fixed_sentinel") not in by_key:
            continue
        gain = float(by_key[(run_id, policy)]["effect_recall"]) - float(
            by_key[(run_id, "fixed_sentinel")]["effect_recall"]
        )
        if gain > 0:
            candidates.append((gain, run_id))
    if not candidates:
        raise RuntimeError("No positive round-2 CMV recall example found")
    best_gain = max(gain for gain, _ in candidates)
    return min(run_id for gain, run_id in candidates if gain == best_gain)


def choose_failure(decisions: list[dict[str, str]]) -> dict[str, str]:
    """Earliest unsafe CMV stop, ties by run id."""
    candidates = [
        row
        for row in decisions
        if row["policy"] == "max_variance"
        and row["decision"] == "STOP"
        and row["stop_safe"].lower() == "false"
    ]
    if not candidates:
        raise RuntimeError("No unsafe CMV stopping candidate found")
    return min(candidates, key=lambda row: (int(row["decision_round"]), row["run_id"]))


def case_bundle(
    case_id: str,
    label: str,
    selection_rule: str,
    run_id: str,
    traces: list[dict[str, str]],
    decision: dict[str, str] | None,
) -> dict[str, object]:
    selected = [
        clean(row, TRACE_FIELDS)
        for row in traces
        if row["run_id"] == run_id and row["policy"] in {"max_variance", "fixed_sentinel"}
    ]
    selected.sort(key=lambda row: (str(row["policy"]), int(row["round"])))
    if len(selected) != 8:
        raise RuntimeError(f"Expected 8 trace rows for {run_id}, found {len(selected)}")
    max_index = max(
        int(item) for row in selected for item in str(row["selected_indices"]).split(";")
    )
    n_doses = max_index // 4 + 1 if max_index < 8 else max_index % 8 + 1
    # The frozen files use index = dose + time * number_of_doses. Infer from source family.
    n_doses = 8 if run_id.startswith("TIP::") else 7
    return {
        "id": case_id,
        "label": label,
        "selection_rule": selection_rule,
        "run_id": run_id,
        "compound": selected[0]["compound"],
        "n_doses": n_doses,
        "times": sorted({int(row["div"]) for row in selected}),
        "traces": selected,
        "candidate_decision": None
        if decision is None
        else {
            field: number(decision[field])
            for field in (
                "decision",
                "decision_round",
                "decision_div",
                "terminal_nrmse",
                "effect_recall",
                "missed_effect_cells",
                "stop_safe",
            )
        },
    }


def main() -> None:
    core = json.loads(CORE.read_text(encoding="utf-8"))
    policy_rows = rows(POLICY)
    paired_rows = rows(PAIRED)
    tipping_traces = rows(TIPPING_TRACES)
    brown_traces = rows(BROWN_TRACES)
    brown_decisions = rows(BROWN_DECISIONS)

    success_id = choose_success(tipping_traces)
    failure_decision = choose_failure(brown_decisions)

    bundle = {
        "schema": "gates-act-defense-replay-v1",
        "generated_for": "2026-10-30 final defense",
        "boundary": {
            "mode": "offline evaluation replay",
            "canonical_policy": core["canonical_acquisition"],
            "early_stopping": "disabled",
            "released_action": core["stopping"]["released_action"],
            "actual_session_savings": core["stopping"]["actual_session_savings"],
            "independent_confirmation": "NO ELIGIBLE INDEPENDENT DATA FOUND",
        },
        "headline": core,
        "policy_summary": [
            {key: number(value) for key, value in row.items()} for row in policy_rows
        ],
        "paired_comparisons": [
            {key: number(value) for key, value in row.items()} for row in paired_rows
        ],
        "cases": [
            case_bundle(
                "success",
                "Acquisition success",
                (
                    "Largest positive round-2 recall difference between CMV and fixed sentinel "
                    "in the Tipping held-out cohort; ties resolved by run_id. Descriptive case, "
                    "not the headline estimate."
                ),
                success_id,
                tipping_traces,
                None,
            ),
            case_bundle(
                "failure",
                "Stopping failure",
                (
                    "Earliest unsafe max-variance STOP candidate in the Brown held-out cohort; "
                    "ties resolved by run_id. This retained failure is why early stopping is "
                    "disabled."
                ),
                failure_decision["run_id"],
                brown_traces,
                failure_decision,
            ),
        ],
        "sources": {
            str(path.relative_to(ROOT)): sha256(path)
            for path in (
                CORE,
                POLICY,
                PAIRED,
                TIPPING_TRACES,
                TIPPING_DECISIONS,
                BROWN_TRACES,
                BROWN_DECISIONS,
            )
        },
    }
    OUT.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "status": "ok",
                "output": str(OUT),
                "cases": [success_id, failure_decision["run_id"]],
            }
        )
    )


if __name__ == "__main__":
    main()
