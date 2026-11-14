# NBA Intelligence Platform

**Advanced Basketball Analytics | Computer Vision | Tactical Intelligence | Biomechanics**

A Python/Streamlit research platform for performance and eventing analytics, tactical and spatial intelligence, and biomechanics/player development.

## Core modules

- **Performance & Eventing:** Demonstration team/player KPI tables and event timelines; validated possession reconstruction and lineup analytics remain on the roadmap.
- **Tactical & Spatial Intelligence:** One full-court realistic NBA-style court (94 × 50 ft), synthetic shot chart, shot-location density and synthetic player-location snapshots.
- **Biomechanics & Player Development:** Local video upload, frame navigation and experimental optional pose overlay; YouTube/HTTPS links support preview only, not remote frame extraction.

## Technology

Python 3.11, Streamlit, DuckDB, Pandas, Plotly, OpenCV and optional MediaPipe. Google Sites is planned as the public-facing portal.

## Installation (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe scripts\bootstrap.py
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Verify the Streamlit app

From the repository folder in Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m streamlit --version
.\.venv\Scripts\python.exe scripts\bootstrap.py
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open http://localhost:8501 in your browser if it does not open automatically. Verify the three pages using Streamlit's sidebar:

- **Performance & Eventing:** synthetic team/player tables and the event timeline.
- **Tactical & Spatial Intelligence:** full realistic court, fictional shot dots and a tracking snapshot.
- **Biomechanics & Player Development:** local video upload, frame navigation and YouTube preview (no remote frame analysis).

Stop the local app with `Ctrl+C` in PowerShell. Optional pose estimation requires `pip install -e ".[pose]"`. These are prototype functions; advanced analysis is still under development.

## Data and licensing

Bundled demo data are fictional. No third-party videos, proprietary NBA datasets, university data or confidential records should be added to this repository without explicit permission. A publicly accessible video URL is not permission to download or republish it.

## Development approach

**One repository, continually improved.** Use small commits, short-lived branches, tests and concise changelog updates. Do not create duplicate version folders.

## Project status

Early-stage research prototype. Automated tactical recognition, verified lineup reconstruction, continuous tracking replay and calibrated biomechanics are planned—not production-ready.
