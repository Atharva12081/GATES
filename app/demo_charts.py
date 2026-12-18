from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go


def trajectory_figure(
    trajectory: pd.DataFrame,
    current_time: float,
    action: str,
    tone: str,
    emphasize_new: bool = False,
) -> go.Figure:
    visible = trajectory[trajectory["decision_time"] <= current_time]
    all_times = trajectory["decision_time"].astype(float).tolist()

    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=all_times,
            y=[0.025] * len(all_times),
            mode="markers",
            name="Candidate schedule",
            marker={"size": 7, "color": "#3B4654"},
            hovertemplate="Candidate time %{x:.0f} h<extra></extra>",
        )
    )
    figure.add_trace(
        go.Scatter(
            x=visible["decision_time"],
            y=visible["probability"],
            mode="lines+markers" if len(visible) > 1 else "markers",
            name="Endpoint prediction",
            line={"color": "#78AEEA", "width": 3},
            marker={
                "size": 10,
                "color": "#8BBBF0",
                "line": {"width": 2, "color": "#13202D"},
            },
            hovertemplate="%{x:.0f} h · P(RPE+) %{y:.1%}<extra></extra>",
        )
    )
    if emphasize_new:
        newest = visible.iloc[-1]
        figure.add_trace(
            go.Scatter(
                x=[newest["decision_time"]],
                y=[newest["probability"]],
                mode="markers",
                name="New observation",
                marker={
                    "size": 22,
                    "color": "rgba(120,174,234,0.18)",
                    "line": {"width": 2, "color": "rgba(139,187,240,0.55)"},
                },
                hoverinfo="skip",
            )
        )
    figure.add_hline(y=0.5, line_dash="dot", line_color="#667281", line_width=1)
    figure.add_annotation(
        x=73,
        y=0.5,
        text="CLASS BOUNDARY",
        showarrow=False,
        xanchor="right",
        yshift=10,
        font={"size": 10, "color": "#798695"},
    )
    if current_time < max(all_times):
        figure.add_vrect(
            x0=current_time,
            x1=max(all_times) + 2,
            fillcolor="rgba(5, 9, 14, 0.58)",
            line_width=0,
            layer="above",
        )
        figure.add_annotation(
            x=(current_time + max(all_times)) / 2,
            y=0.84,
            text="NOT YET OBSERVED",
            showarrow=False,
            font={"size": 9, "color": "#596575"},
        )
    figure.add_vline(x=current_time, line_color="#78AEEA", line_width=1.6, opacity=0.9)
    figure.add_annotation(
        x=current_time,
        y=1.02,
        text=f"{current_time:.0f} h",
        showarrow=False,
        bgcolor="#142131",
        bordercolor="#44617F",
        borderpad=4,
        font={"size": 11, "color": "#9CC5EF"},
    )
    figure.update_layout(
        height=310,
        margin={"l": 50, "r": 18, "t": 22, "b": 42},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "Inter, ui-sans-serif, system-ui", "color": "#AEB8C4", "size": 12},
        hoverlabel={
            "bgcolor": "#18202B",
            "font_color": "#F4F7FA",
            "bordercolor": "#364150",
        },
        showlegend=False,
        transition={"duration": 500, "easing": "cubic-in-out"},
        uirevision="gates-frozen-evidence",
        xaxis={
            "title": "OBSERVATION TIME (h)",
            "range": [10, 74],
            "tickvals": all_times,
            "gridcolor": "#222B36",
            "zeroline": False,
            "fixedrange": True,
        },
        yaxis={
            "title": "P(RPE+)",
            "range": [0, 1.06],
            "tickformat": ".0%",
            "dtick": 0.25,
            "gridcolor": "#222B36",
            "zeroline": False,
            "fixedrange": True,
        },
    )
    return figure


def risk_savings_figure(frontier: pd.DataFrame) -> go.Figure:
    names = {
        "fixed_time": "Fixed time",
        "naive_confidence": "Naive confidence",
        "calibrated_non_group": "Non-group calibration",
        "cbes_style": "CBES-style",
        "gates_without_ood": "GATES without refusal",
        "gates_full": "Full GATES",
    }
    colors = {
        "fixed_time": "#657180",
        "naive_confidence": "#697482",
        "calibrated_non_group": "#747F8D",
        "cbes_style": "#7E8996",
        "gates_without_ood": "#7E91A6",
        "gates_full": "#62B995",
    }
    figure = go.Figure()
    for method, name in names.items():
        data = frontier[frontier["method"] == method].sort_values("observation_savings")
        figure.add_trace(
            go.Scatter(
                x=data["observation_savings"] * 100,
                y=data["EESR"] * 100,
                mode="lines+markers",
                name=name,
                opacity=1 if method == "gates_full" else 0.48,
                line={"width": 4 if method == "gates_full" else 1.5, "color": colors[method]},
                marker={"size": 8 if method == "gates_full" else 5},
            )
        )
    selected = frontier[
        (frontier["method"] == "gates_full") & (frontier["parameter"] == 0.05)
    ].iloc[0]
    figure.add_trace(
        go.Scatter(
            x=[selected["observation_savings"] * 100],
            y=[selected["EESR"] * 100],
            mode="markers+text",
            name="Selected 5% operating point",
            text=["Selected Full GATES"],
            textposition="top right",
            marker={
                "size": 15,
                "color": "#62B995",
                "symbol": "circle-open",
                "line": {"width": 3},
            },
        )
    )
    figure.add_hline(
        y=5,
        line_dash="dot",
        line_color="#D7A84A",
        annotation_text="5% operating target",
    )
    figure.update_layout(
        height=390,
        margin={"l": 55, "r": 25, "t": 25, "b": 50},
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "Inter, ui-sans-serif, system-ui", "color": "#AEB8C4", "size": 12},
        xaxis={"title": "Observation savings (%)", "gridcolor": "#222B36", "zeroline": False},
        yaxis={"title": "Observed EESR (%)", "gridcolor": "#222B36", "zeroline": False},
        legend={"orientation": "h", "y": -0.28},
    )
    return figure
