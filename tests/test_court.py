import pandas as pd
import plotly.graph_objects as go
from nba_intelligence.tactical.court import (
    BOUNDARY_WIDTH,
    COURT_MARGIN_FT,
    court_figure,
    draw_court,
)


def test_court_geometry_bounds():
    fig = court_figure()
    assert tuple(fig.layout.xaxis.range) == (-COURT_MARGIN_FT - 0.5, 94 + COURT_MARGIN_FT + 0.5)
    assert tuple(fig.layout.yaxis.range) == (-COURT_MARGIN_FT - 0.5, 50 + COURT_MARGIN_FT + 0.5)
    assert len(fig.layout.shapes) > 50


def test_full_court_preserves_shots_on_both_sides():
    shots = pd.DataFrame([
        {"x_ft":12,"y_ft":10,"made":1,"player_id":"P1"},
        {"x_ft":80,"y_ft":30,"made":0,"player_id":"P2"},
    ])
    fig = court_figure(shots=shots)
    trace = [t for t in fig.data if t.name == "Synthetic shots"][0]
    assert list(trace.x) == [12, 80]
    assert fig.layout.xaxis.range[1] > 94


def test_realistic_court_has_both_three_point_arcs_and_all_boundary_lines():
    fig = draw_court(go.Figure())
    paths = [str(s.path) for s in fig.layout.shapes if s.type == "path"]
    assert sum("M " in p for p in paths) >= 8
    boundary = [s for s in fig.layout.shapes
                if s.type == "line" and s.line.width == BOUNDARY_WIDTH]
    assert len(boundary) == 4


def test_court_is_fixed_no_view_style_switch_parameters():
    import inspect
    parameters = inspect.signature(court_figure).parameters
    assert "view" not in parameters
    assert "style" not in parameters


def test_perimeter_maintains_true_94x50_coordinate_system():
    fig = court_figure()
    boundary = [s for s in fig.layout.shapes
                if s.type == "line" and s.line.width == BOUNDARY_WIDTH]
    assert len(boundary) == 4
    assert BOUNDARY_WIDTH > 2
    assert fig.layout.xaxis.range[0] < 0
    assert fig.layout.yaxis.range[1] > 50


def test_paint_and_basket_geometry_remain_symmetric():
    fig = draw_court(go.Figure())
    rims = sorted((round(s.x0 + s.x1, 2) / 2 for s in fig.layout.shapes
                   if s.type == "circle" and s.line.color == "#D55436"))
    assert rims == [5.25, 88.75]
    lanes = [(s.x0, s.x1, s.y0, s.y1) for s in fig.layout.shapes
             if s.type == "rect" and s.y0 == 17 and s.y1 == 33
             and s.line.width > 0]
    assert sorted(lanes) == [(0, 19, 17, 33), (75, 94, 17, 33)]


def test_playing_boundary_is_closed_with_four_explicit_lines():
    fig = court_figure()
    segments = [(s.x0, s.y0, s.x1, s.y1)
                for s in fig.layout.shapes
                if s.type == "line" and s.line.width == BOUNDARY_WIDTH]
    assert segments == [
        (0, 0, 94, 0),
        (94, 0, 94, 50),
        (94, 50, 0, 50),
        (0, 50, 0, 0),
    ]
    # Court boundary lines must be drawn *after* all interior court markings.
    assert segments == [
        (s.x0, s.y0, s.x1, s.y1)
        for s in fig.layout.shapes[-4:]
    ]


def test_boundary_does_not_modify_overlay_positions():
    shots = pd.DataFrame([
        {"x_ft": 0, "y_ft": 0, "made": 1, "player_id": "C1"},
        {"x_ft": 94, "y_ft": 50, "made": 0, "player_id": "C2"},
    ])
    fig = court_figure(shots=shots)
    trace = next(t for t in fig.data if t.name == "Synthetic shots")
    assert list(trace.x) == [0, 94]
    assert list(trace.y) == [0, 50]
