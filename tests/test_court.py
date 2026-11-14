import pandas as pd
import plotly.graph_objects as go
from nba_intelligence.tactical.court import court_figure, draw_court


def test_court_geometry_bounds():
    fig = court_figure()
    assert tuple(fig.layout.xaxis.range) == (-1, 95)
    assert tuple(fig.layout.yaxis.range) == (-1, 51)
    assert len(fig.layout.shapes) > 50


def test_full_court_preserves_shots_on_both_sides():
    shots = pd.DataFrame([
        {"x_ft":12,"y_ft":10,"made":1,"player_id":"P1"},
        {"x_ft":80,"y_ft":30,"made":0,"player_id":"P2"},
    ])
    fig = court_figure(shots=shots)
    trace = [t for t in fig.data if t.name == "Synthetic shots"][0]
    assert list(trace.x) == [12, 80]
    assert fig.layout.xaxis.range[1] == 95


def test_realistic_court_has_both_three_point_arcs_and_all_boundary_lines():
    fig = draw_court(go.Figure())
    paths = [str(s.path) for s in fig.layout.shapes if s.type == "path"]
    assert sum("M " in p for p in paths) >= 8
    bounds = [s for s in fig.layout.shapes
              if s.type == "rect" and s.x0 == 0 and s.x1 == 94 and s.y0 == 0 and s.y1 == 50]
    assert any(s.line.width == 3 for s in bounds)


def test_court_is_fixed_no_view_style_switch_parameters():
    import inspect
    parameters = inspect.signature(court_figure).parameters
    assert "view" not in parameters
    assert "style" not in parameters
