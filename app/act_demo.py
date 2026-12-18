from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
V2 = ROOT / "artifacts" / "act_v2"
V3 = ROOT / "artifacts" / "act_v3"
CANONICAL = ROOT / "artifacts" / "act" / "canonical"


@st.cache_data(show_spinner=False)
def load_core_evidence():
    return (
        pd.read_csv(V3 / "tipping_fresh_traces.csv"),
        pd.read_csv(V3 / "tipping_fresh_decisions.csv"),
        pd.read_csv(CANONICAL / "paired_comparisons.csv"),
        json.loads((CANONICAL / "core_evidence.json").read_text()),
    )


@st.cache_data(show_spinner=False)
def load_vision_evidence():
    return (
        json.loads((CANONICAL / "ooc_vision_evidence.json").read_text()),
        json.loads((CANONICAL / "brain_vision_evidence.json").read_text()),
        json.loads((CANONICAL / "vision_audit.json").read_text()),
    )


def _selected_matrix(indices: str) -> np.ndarray:
    matrix = np.zeros((8, 4))
    for index in map(int, indices.split(";")):
        matrix[index % 8, index // 8] = 1
    return matrix


def _selection_figure(indices: str) -> go.Figure:
    figure = go.Figure(
        go.Heatmap(
            z=_selected_matrix(indices),
            x=["DIV5", "DIV7", "DIV9", "DIV12"],
            y=[f"Dose rank {index}" for index in range(8)],
            colorscale=[[0, "#101820"], [1, "#65D6C4"]],
            showscale=False,
            hovertemplate="%{y}<br>%{x}<br>%{z:.0f} selected<extra></extra>",
        )
    )
    figure.update_layout(
        height=380,
        margin={"l": 90, "r": 15, "t": 35, "b": 35},
        paper_bgcolor="#070b10",
        plot_bgcolor="#070b10",
        font={"color": "#c8d5de"},
        title="Chronological measurements available to the policy",
    )
    return figure


def _recall_figure(traces: pd.DataFrame) -> go.Figure:
    order = ["max_variance", "risk_sensitive", "maximin", "fixed_sentinel", "random"]
    values = (
        traces.loc[traces["round"].isin([2, 3])]
        .groupby("policy")["effect_recall"]
        .mean()
        .reindex(order)
    )
    colors = ["#65D6C4", "#748FFC", "#69DB7C", "#ADB5BD", "#FF922B"]
    figure = go.Figure(
        go.Bar(
            x=[label.replace("_", " ").title() for label in order],
            y=values,
            marker_color=colors,
            text=[f"{value:.1%}" for value in values],
            textposition="outside",
        )
    )
    figure.update_layout(
        height=380,
        margin={"l": 55, "r": 15, "t": 35, "b": 80},
        paper_bgcolor="#070b10",
        plot_bgcolor="#070b10",
        font={"color": "#c8d5de"},
        title="Fresh shifted-cohort effect recall",
        yaxis={"title": "Protected effect recall", "range": [0.88, 1.01], "tickformat": ".0%"},
        showlegend=False,
    )
    return figure


def render_act_demo() -> None:
    traces, decisions, comparisons, evidence = load_core_evidence()
    st.markdown("## GATES-ACT // adaptive neural-assay console")
    st.caption(
        "76 independent compound groups across three public neural MEA datasets · "
        "cost-aware maximum variance · finite-sample stopping release gate"
    )
    st.info(
        "EARLY STOPPING LOCKED. The current evidence does not meet the 5% unsafe-stop "
        "risk limit, so the released action is COMPLETE or ABSTAIN."
    )

    runs = traces[["run_id", "compound"]].drop_duplicates()
    controls = st.columns([2.2, 1.4, 1.2])
    run_id = controls[0].selectbox(
        "Fresh confirmation run",
        runs["run_id"].tolist(),
        format_func=lambda value: runs.set_index("run_id").loc[value, "compound"],
    )
    policy = controls[1].selectbox(
        "Acquisition policy",
        ["max_variance", "risk_sensitive", "maximin", "fixed_sentinel", "random"],
        format_func=lambda value: value.replace("_", " ").title(),
    )
    round_index = controls[2].slider("Available round", 1, 4, 2)
    path = traces.loc[(traces["run_id"] == run_id) & (traces["policy"] == policy)].sort_values(
        "round"
    )
    current = path.loc[path["round"] == round_index].iloc[0]
    replay = decisions.loc[(decisions["run_id"] == run_id) & (decisions["policy"] == policy)].iloc[
        0
    ]
    replay_action = (
        str(replay["decision"]) if round_index >= int(replay["decision_round"]) else "CONTINUE"
    )
    action = "ABSTAIN" if replay_action == "ABSTAIN" else "COMPLETE"
    metrics = st.columns(6)
    metrics[0].metric("Release action", action)
    metrics[1].metric("Replay candidate", replay_action)
    metrics[2].metric("Current DIV", int(current["div"]))
    metrics[3].metric("Effect recall", f"{current['effect_recall']:.1%}")
    metrics[4].metric("Effect precision", f"{current['effect_precision']:.1%}")
    metrics[5].metric("Hidden NRMSE", f"{current['nrmse']:.3f}")
    left, right = st.columns(2)
    with left:
        st.plotly_chart(_selection_figure(str(current["selected_indices"])), width="stretch")
    with right:
        st.plotly_chart(_recall_figure(traces), width="stretch")

    st.markdown("### Independent acceptance gate")
    stopping = evidence["stopping"]
    pooled = evidence["pooled_group_weighted"]
    gate = st.columns(4)
    gate[0].metric("Pooled effect recall", f"{pooled['effect_recall']:.2%}")
    gate[1].metric("Pooled hidden NRMSE", f"{pooled['nrmse']:.3f}")
    gate[2].metric(
        "Unsafe-risk upper bound",
        f"{stopping['one_sided_95pct_unsafe_rate_upper_bound']:.1%}",
    )
    gate[3].metric("Actual session savings", f"{stopping['actual_session_savings']:.0%}")
    fixed = comparisons.loc[
        comparisons["baseline"].eq("fixed_sentinel") & comparisons["metric"].eq("effect_recall")
    ].iloc[0]
    random = comparisons.loc[
        comparisons["baseline"].eq("random") & comparisons["metric"].eq("effect_recall")
    ].iloc[0]
    st.success(
        f"Canonical policy: conditional maximum variance. Across 76 external groups it "
        f"achieves {pooled['effect_recall']:.2%} protected recall and the lowest pooled "
        f"NRMSE. Recall advantage: {fixed['difference']:.2%} vs fixed sentinels "
        f"(p={fixed['paired_sign_flip_p']:.4f}) and {random['difference']:.2%} vs random "
        f"(p={random['paired_sign_flip_p']:.4f}). Early stopping remains locked."
    )

    with st.expander("Frozen v2 evidence boundary"):
        v2 = json.loads((V2 / "summary.json").read_text())
        st.write(
            "v2 remains unchanged: five post-seed stops, zero unsafe replay stops, 5.36% "
            "session reduction, and 57.3% mean hidden affected-cell recall among stops. "
            "The canonical system does not overwrite those artifacts or reinterpret them as "
            "prospective evidence."
        )
        st.json(v2)

    with st.expander("Independent imaging stress tests"):
        ooc, brain, audit = load_vision_evidence()
        st.warning(
            "These image datasets are not paired with the MEA benchmark. They test upstream "
            "measurement reliability and do not create a multimodal acquisition claim."
        )
        study = st.radio(
            "Stress test",
            ["OOC quality under chronological shift", "Brain organoids across laboratories"],
            horizontal=True,
            key="vision_study",
        )
        if study.startswith("OOC"):
            result = ooc["test"]
            columns = st.columns(5)
            columns[0].metric("Protected images", f"{result['images']:,}")
            columns[1].metric("AUROC", f"{result['auroc']:.3f}")
            columns[2].metric("Average precision", f"{result['average_precision']:.3f}")
            columns[3].metric("Authorized PASS", f"{result['automatic_pass_coverage']:.0%}")
            columns[4].metric("Unsafe passes", result["unsafe_passes"])
            st.error(
                "Release gate failed on independent dates. Every image remains RETAKE_OR_REVIEW; "
                "GATES-ACT claims no automated image-review savings."
            )
        else:
            laboratory = st.selectbox(
                "Protected laboratory",
                ["LabA", "LabB"],
                format_func=lambda value: (
                    "Lab A (training laboratory)"
                    if value == "LabA"
                    else "Lab B (unseen laboratory)"
                ),
                key="brain_laboratory",
            )
            ours = brain["protected_test"]["lraspp_lab_a_only"][laboratory]
            reference = brain["published_locked_subset"][laboratory]["SegFormer"]
            release = brain["selective_measurement"][laboratory]
            columns = st.columns(5)
            columns[0].metric("Protected organoids", ours["organoids"])
            columns[1].metric("LR-ASPP Dice", f"{ours['mean_dice']:.3f}")
            columns[2].metric("SegFormer Dice", f"{reference['mean_dice']:.3f}")
            columns[3].metric("Area error >10%", f"{ours['area_error_over_10_percent']:.1%}")
            columns[4].metric("Released coverage", f"{release['shift_gated_coverage']:.1%}")
            if laboratory == "LabB":
                st.error(
                    "The Lab-A-only model degrades and loses to the published multi-lab "
                    "SegFormer. The shift gate releases no Lab-B image."
                )
            else:
                st.success(
                    "In-domain segmentation is accurate, but this does not authorize an unseen "
                    "laboratory."
                )
        st.caption(f"Independent recomputation audit: {audit['status']}")
