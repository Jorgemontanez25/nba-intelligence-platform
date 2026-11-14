import streamlit as st

st.set_page_config(page_title="NBA Intelligence Platform", page_icon="🏀", layout="wide")
st.title("NBA Intelligence Platform")
st.caption("Research prototype | Synthetic data only")
st.info("This prototype does not contain or retrieve NBA-proprietary game data. All bundled stats, events and tracking are fictional.")
st.markdown("""
### Explore the platform
- **Performance & Eventing** — Demonstration team/player KPIs, events, and basic comparisons.
- **Tactical & Spatial Intelligence** — Synthetic shot chart and player-position snapshots.
- **Biomechanics & Player Development** — Local video upload, frame navigation, and angle geometry reference.

The foundation is designed for one evolving repository with auditable inputs, explicit permission checks, and automated validation.
""")
st.warning("Possession reconstruction, accurate defensive coverage classification, play recognition and validated biomechanics are planned—not implemented.")
