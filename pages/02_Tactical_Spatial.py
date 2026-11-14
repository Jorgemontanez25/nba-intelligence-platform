import pandas as pd
import streamlit as st
from nba_intelligence.core.config import DEMO_DIR
from nba_intelligence.tactical.court import court_figure

st.title("Tactical & Spatial Intelligence")
st.caption("Full-size realistic NBA-style court · Demonstration mode · All shots and positions are synthetic")
try:
    shots = pd.read_csv(DEMO_DIR / "shots.csv")
    tracking = pd.read_csv(DEMO_DIR / "tracking.csv")
except FileNotFoundError:
    st.error("Please run: python scripts/bootstrap.py")
    st.stop()
shot_tab, tracking_tab, roadmap_tab = st.tabs(["Shooting Map", "Tracking Snapshot", "Future Tracking Features"])
with shot_tab:
    team = st.selectbox("Team", sorted(shots.team_id.unique()), key="shots_team")
    filtered = shots[shots.team_id == team]
    density = st.toggle("Show shot location density", value=False)
    st.plotly_chart(court_figure(shots=filtered, show_heatmap=density), use_container_width=True)
    st.metric("Attempts (synthetic)", len(filtered))
    st.caption("Density represents synthetic shot locations, NOT player movement or optical tracking.")
with tracking_tab:
    frame = st.select_slider("Snapshot", options=sorted(tracking.frame_id.unique()))
    st.plotly_chart(court_figure(tracking=tracking[tracking.frame_id == frame]), use_container_width=True)
    st.caption("Synthetic position snapshots. Player trajectories, defensive coverages and live replay are not supported.")
with roadmap_tab:
    st.info("Spatial occupancy heatmaps, tracking replay, defensive coverages and play recognition require authorized data and model validation.")
