from __future__ import annotations

import streamlit as st
from act_demo import render_act_demo
from demo_data import load_evidence
from terminal_component import build_terminal_html

st.set_page_config(
    page_title="GATES // Frozen Evidence Terminal",
    page_icon="◫",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      html, body, [data-testid="stAppViewContainer"], .stApp {
        background: #05080b !important;
      }
      [data-testid="stHeader"], [data-testid="stToolbar"],
      [data-testid="stDecoration"], footer { display: none !important; }
      [data-testid="stMainBlockContainer"] {
        max-width: none !important;
        padding: 0 !important;
      }
      [data-testid="stIFrame"] { display: block; border: 0 !important; }
      iframe { display: block; border: 0 !important; background: #05080b; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner=False)
def cached_evidence():
    return load_evidence()


act_tab, gates_tab = st.tabs(["GATES-ACT LAB", "ORIGINAL GATES EVIDENCE"])
with act_tab:
    render_act_demo()
with gates_tab:
    st.iframe(
        build_terminal_html(cached_evidence()),
        width="stretch",
        height=960,
        tab_index=0,
    )
