from __future__ import annotations

import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from research_demo_data import (
    DIRECT,
    OPPORTUNITY,
    baseline_table,
    decision_ledger,
    load_research_evidence,
    run_summary,
)

OUTCOME_ORDER = [
    "direct observation",
    "correct inferred effect",
    "correct inferred no-effect",
    "false effect call",
    "missed effect",
    "deferred true effect",
    "deferred non-effect",
]
OUTCOME_COLORS = ["#4dabf7", "#2f9e44", "#8ce99a", "#e03131", "#ff922b", "#ffd43b", "#868e96"]


@st.cache_data(show_spinner=False)
def evidence():
    return load_research_evidence()


def _matrix(frame: pd.DataFrame, column: str, default=np.nan) -> np.ndarray:
    result = np.full((7, 4), default, dtype=object if column == "outcome" else float)
    for row in frame.itertuples(index=False):
        result[int(row.dose_rank) - 1, int(row.day_index)] = getattr(row, column)
    return result


def _measurement_map(frame: pd.DataFrame, reveal: bool) -> go.Figure:
    selected = _matrix(frame.assign(selected=frame["directly_observed"].astype(int)), "selected")
    hover = np.empty((7, 4), dtype=object)
    for row in frame.itertuples(index=False):
        reference = f"{row.truth:+.3f}" if reveal else "hidden until reference reveal"
        hover[int(row.dose_rank) - 1, int(row.day_index)] = (
            f"Dose rank {row.dose_rank}<br>Day {row.day_index + 1}<br>"
            f"{'Observed' if row.directly_observed else 'Hidden'}<br>Reference: {reference}"
        )
    figure = go.Figure(
        go.Heatmap(
            z=selected.astype(float),
            x=["Day 1", "Day 2", "Day 3", "Day 4"],
            y=[f"Rank {rank}" for rank in range(1, 8)],
            colorscale=[[0, "#212529"], [1, "#4dabf7"]],
            showscale=False,
            text=hover,
            hovertemplate="%{text}<extra></extra>",
        )
    )
    figure.update_layout(title="What the assay actually measured", height=430, margin=dict(t=55))
    return figure


def _decision_map(frame: pd.DataFrame, reveal: bool) -> go.Figure:
    outcomes = _matrix(frame, "outcome")
    codes = np.vectorize(OUTCOME_ORDER.index)(outcomes)
    scale = []
    for index, color in enumerate(OUTCOME_COLORS):
        start = index / len(OUTCOME_COLORS)
        end = (index + 1) / len(OUTCOME_COLORS)
        scale.extend([[start, color], [end, color]])
    hover = np.empty((7, 4), dtype=object)
    for row in frame.itertuples(index=False):
        reference = f"{row.truth:+.3f}" if reveal else "click reveal to audit"
        predictions = (
            "direct measurement"
            if row.directly_observed
            else f"GATES {row.gates:+.3f}; residual {row.selected_residual:+.3f}"
        )
        hover[int(row.dose_rank) - 1, int(row.day_index)] = (
            f"{row.decision}<br>{row.outcome}<br>{predictions}<br>Reference: {reference}"
        )
    figure = go.Figure(
        go.Heatmap(
            z=codes,
            zmin=0,
            zmax=len(OUTCOME_COLORS),
            x=["Day 1", "Day 2", "Day 3", "Day 4"],
            y=[f"Rank {rank}" for rank in range(1, 8)],
            colorscale=scale,
            showscale=False,
            text=hover,
            hovertemplate="%{text}<extra></extra>",
        )
    )
    figure.update_layout(title="Decision and abstention ledger", height=430, margin=dict(t=55))
    return figure


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    st.set_page_config(page_title="GATES-ACT scientific audit", layout="wide")
    try:
        decisions, metrics, falsification, opportunity = evidence()
    except (FileNotFoundError, KeyError, OSError, ValueError) as error:
        st.error(
            "The frozen research evidence bundle is missing or invalid. "
            "Stop the demonstration and rerun the documented audit commands."
        )
        st.exception(error)
        st.stop()
    st.title("GATES-ACT // scientific decision audit")
    st.caption(
        "Noncanonical development demonstration · real saved out-of-fold outputs · 16/32 physical "
        "cells · no early stopping or claimed laboratory-session savings"
    )
    st.warning(
        "Evidence boundary: 99 previously examined development compound groups. This is not "
        "independent confirmation. The canonical release remains conditional maximum variance."
    )

    high = decisions.loc[decisions["policy"].eq("highest_three_doses")]
    choices = high[["run_id", "compound_group"]].drop_duplicates().sort_values("compound_group")
    preferred = "TC::Bifenthrin"
    default = (
        choices["run_id"].tolist().index(preferred)
        if preferred in choices["run_id"].tolist()
        else 0
    )
    left, right = st.columns([3, 1])
    run_id = left.selectbox(
        "Development run group",
        choices["run_id"].tolist(),
        index=default,
        format_func=lambda value: choices.set_index("run_id").loc[value, "compound_group"],
    )
    reveal = right.toggle("Reveal full-assay reference", value=False)
    try:
        ledger = decision_ledger(decisions, run_id, "highest_three_doses")
    except ValueError as error:
        st.error("The selected run does not have a complete 28-cell treated-response ledger.")
        st.exception(error)
        st.stop()
    summary = run_summary(ledger)
    cards = st.columns(6)
    cards[0].metric("Observed treated cells", f"{summary['observed_cells']}/28")
    cards[1].metric("Physical budget", "16/32")
    cards[2].metric("Reference effects", summary["reference_effects"] if reveal else "hidden")
    cards[3].metric("Confirmed effects", summary["confirmed_effects"])
    cards[4].metric("Wrong decisions", summary["wrong_decisions"] if reveal else "hidden")
    cards[5].metric("Abstentions", summary["abstentions"])

    plot_left, plot_right = st.columns(2)
    plot_left.plotly_chart(_measurement_map(ledger, reveal), width="stretch")
    plot_right.plotly_chart(_decision_map(ledger, reveal), width="stretch")
    st.caption(
        "Decision colors: blue = direct observation; green = correct inferred release; "
        "red/orange = wrong release; yellow/gray = deferred. Hover any cell for its ledger entry."
    )

    st.subheader("Traceable response-cell ledger")
    display = ledger[
        [
            "day_index",
            "dose_rank",
            "directly_observed",
            "truth",
            "gates",
            "selected_residual",
            "model_disagreement",
            "margin",
            "decision",
            "outcome",
        ]
    ].copy()
    if not reveal:
        display.loc[~display["directly_observed"], "truth"] = np.nan
        display["outcome"] = np.where(
            display["directly_observed"], "direct observation", "reference hidden"
        )
    st.dataframe(display, width="stretch", hide_index=True)
    safe_run_id = "".join(character if character.isalnum() else "_" for character in run_id)
    st.download_button(
        "Download displayed decision ledger (CSV)",
        data=display.to_csv(index=False).encode("utf-8"),
        file_name=f"gates_act_{safe_run_id}_decision_ledger.csv",
        mime="text/csv",
    )
    st.caption(
        "Hidden effect release requires same-sign agreement of two out-of-fold models beyond the "
        "0.40 effect threshold. A calibrated fold-specific no-effect margin controls release; all "
        "other hidden cells remain NEEDS MORE EVIDENCE. Model disagreement is diagnostic, not a "
        "claimed calibrated probability."
    )

    st.subheader("Matched-budget baseline and falsification")
    comparison = baseline_table(metrics, falsification, opportunity)
    formatted = comparison.copy()
    for column in [
        "confirmed_effect_precision",
        "total_discovery_recall",
        "protected_recall",
        "decisive_coverage",
        "run_group_sensitivity",
    ]:
        formatted[column] = formatted[column].map(
            lambda value: "—" if pd.isna(value) else f"{value:.2%}"
        )
    st.dataframe(formatted, width="stretch", hide_index=True)
    ai = falsification["incremental_ai_vs_direct_only"]
    true_effect_cells = ai["true_effect_cells"]
    st.info(
        f"Incremental AI contribution over direct high-dose measurement: +{true_effect_cells} "
        f"true inferred cells, +{ai['effect_recall_points']:.2%} recall, "
        f"+{ai['coverage_points']:.2%} coverage, {ai['false_effect_cells']} false effect calls, "
        f"and {ai['additional_active_run_groups']} additional active run groups."
    )

    st.subheader("Scientific opportunity ceiling")
    patterns = opportunity["biological_patterns"]
    oracle = opportunity["oracle_upper_bound"]
    opportunity_cards = st.columns(5)
    opportunity_cards[0].metric("Active run groups", opportunity["population"]["active_run_groups"])
    opportunity_cards[1].metric(
        "Missed by fixed high dose", patterns["fixed_high_dose_direct_missed_active_groups"]
    )
    opportunity_cards[2].metric("Lower-dose-only", patterns["lower_dose_only_active_groups"])
    opportunity_cards[3].metric(
        "Oracle group gain", f"{oracle['run_group_sensitivity_opportunity_points']:.2%}"
    )
    opportunity_cards[4].metric("Oracle cell capture", f"{oracle['direct_cell_capture']:.2%}")
    st.error(
        "Prespecified decision: STOP ALGORITHMIC SEARCH. Only two active run groups remain, and "
        "legal scores do not identify them reliably. The oracle cell-level gap mainly represents "
        "finer phenotype mapping in compounds already known to be active."
    )

    with st.expander("Evidence provenance and hashes"):
        paths = [
            DIRECT / "direct_discovery_decisions.parquet",
            DIRECT / "direct_discovery_metrics.csv",
            OPPORTUNITY / "opportunity_summary.json",
        ]
        st.json(
            {
                str(path.relative_to(Path(__file__).resolve().parents[1])): _sha256(path)
                for path in paths
            }
        )
        st.code("uv run streamlit run app/gates_act_research_demo.py")


if __name__ == "__main__":
    main()
