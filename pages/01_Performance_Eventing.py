import streamlit as st
import pandas as pd
from nba_intelligence.core.config import DEMO_DIR
from nba_intelligence.performance.kpis import demo_player_summary, demo_team_summary

st.title("Performance & Eventing")
st.caption("Demonstration • Fictional teams and simplified events • NOT official NBA possession statistics")
try:
    events = pd.read_csv(DEMO_DIR / "events.csv")
    players = pd.read_csv(DEMO_DIR / "players.csv")
except FileNotFoundError:
    st.error("Demo dataset missing. Run: python scripts/bootstrap.py")
    st.stop()
team, player, event = st.tabs(["Team Overview", "Player Performance", "Event Timeline"])
with team:
    st.subheader("Team KPIs — synthetic opportunities")
    st.dataframe(demo_team_summary(events), hide_index=True, use_container_width=True)
    st.caption("Opportunities shown are not official basketball possessions. ORtg, DRtg and NetRtg will be enabled after validated possession reconstruction.")
with player:
    st.subheader("Player Production — demo")
    summary = demo_player_summary(events).merge(players[["player_id", "player_name"]], on="player_id")
    st.dataframe(summary[["player_name", "points", "demo_shot_attempts"]], hide_index=True, use_container_width=True)
    st.bar_chart(summary.set_index("player_name")["points"])
with event:
    st.subheader("Simplified Event Timeline")
    st.dataframe(events, hide_index=True, use_container_width=True)
    st.warning("Substitutions, possession boundaries and lineup matchups are intentionally NOT reconstructed.")
