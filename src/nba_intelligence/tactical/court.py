"""Fixed full-size NBA-style court for reproducible basketball visualizations.

Court coordinates are feet: x in [0, 94], y in [0, 50]. The full-court
realistic presentation is deliberately fixed; overlays never flip or crop
source coordinates. This is analytical artwork, not an official NBA asset.
"""
from __future__ import annotations
from math import asin, cos, pi, sin, sqrt
import plotly.graph_objects as go

COURT_LENGTH_FT = 94.0
COURT_WIDTH_FT = 50.0
WOOD = "#D6A269"
WOOD_ALT = "#DEAD75"
WOOD_KEY = "#C88F57"
WOOD_APRON = "#BA8554"
PAINT_LINE = "#FFF9EE"
RIM = "#D55436"

# Court boundaries stay at true data coordinates; only the *display* is padded.
COURT_MARGIN_FT = 2.25
BOUNDARY_WIDTH = 5
MAIN_LINE_WIDTH = 2.1
MINOR_LINE_WIDTH = 1.1


def _line(fig, x0, y0, x1, y1, color=PAINT_LINE, width=2, dash=None):
    fig.add_shape(type="line", x0=x0, y0=y0, x1=x1, y1=y1,
                  line=dict(color=color, width=width, dash=dash), layer="above")


def _rect(fig, x0, y0, x1, y1, color=PAINT_LINE, fill=None, width=2):
    fig.add_shape(type="rect", x0=x0, y0=y0, x1=x1, y1=y1,
                  line=dict(color=color, width=width),
                  fillcolor=fill or "rgba(0,0,0,0)", layer="above")


def _circle(fig, cx, cy, radius, color=PAINT_LINE, width=2, dash=None):
    fig.add_shape(type="circle", x0=cx-radius, x1=cx+radius,
                  y0=cy-radius, y1=cy+radius,
                  line=dict(color=color, width=width, dash=dash), layer="above")


def _arc(fig, cx, cy, radius, start, end, color=PAINT_LINE, width=2, dash=None, samples=96):
    points = [(cx + radius*cos(start + (end-start)*i/(samples-1)),
               cy + radius*sin(start + (end-start)*i/(samples-1)))
              for i in range(samples)]
    path = "M " + " L ".join(f"{x:.5f},{y:.5f}" for x,y in points)
    fig.add_shape(type="path", path=path, line=dict(color=color, width=width, dash=dash),
                  layer="above")


def _draw_playing_boundary(fig: go.Figure) -> None:
    """Draw four joined, unmistakable sidelines/baselines at the true court limits.

    The segment endpoints are intentional and do not inset or scale coordinates.
    Drawing each side after all other court features keeps the playable area
    visually separated from the surrounding wooden apron.
    """
    edges = (
        (0, 0, COURT_LENGTH_FT, 0),
        (COURT_LENGTH_FT, 0, COURT_LENGTH_FT, COURT_WIDTH_FT),
        (COURT_LENGTH_FT, COURT_WIDTH_FT, 0, COURT_WIDTH_FT),
        (0, COURT_WIDTH_FT, 0, 0),
    )
    for x0, y0, x1, y1 in edges:
        _line(fig, x0, y0, x1, y1, color=PAINT_LINE, width=BOUNDARY_WIDTH)


def draw_court(fig: go.Figure) -> go.Figure:
    """Render a fixed realistic full court with accurate 94 x 50 ft boundaries.

    The surrounding wood apron provides visual breathing room. Court markings
    remain at the actual court coordinates, preserving shooting/tracking data.
    """
    margin = COURT_MARGIN_FT

    # Subtle surrounding apron: the painted court boundary is still at 0/94/0/50.
    fig.add_shape(
        type="rect", x0=-margin, x1=COURT_LENGTH_FT + margin,
        y0=-margin, y1=COURT_WIDTH_FT + margin,
        line=dict(width=0), fillcolor=WOOD_APRON, layer="below",
    )
    # Hardwood planks. Use less contrast than the original striped floor.
    for x in range(0, int(COURT_LENGTH_FT), 4):
        fig.add_shape(
            type="rect", x0=x, x1=min(x + 4, COURT_LENGTH_FT),
            y0=0, y1=COURT_WIDTH_FT,
            line=dict(width=0),
            fillcolor=WOOD_ALT if (x // 4) % 2 else WOOD,
            layer="below",
        )

    # Paint the keys *behind* the court markings; no overlap at boundaries.
    for x0, x1 in ((0, 19), (75, 94)):
        fig.add_shape(
            type="rect", x0=x0, x1=x1, y0=17, y1=33,
            line=dict(width=0), fillcolor=WOOD_KEY, layer="below",
        )

    # Hardwood seams are faint and should not overpower court lines.
    for x in range(4, 94, 4):
        _line(fig, x, 0, x, COURT_WIDTH_FT,
              color="rgba(100,63,34,0.085)", width=0.55)

    # The outer line is drawn last to give it clean, connected corners.
    _line(fig, 47, 0, 47, COURT_WIDTH_FT, width=MAIN_LINE_WIDTH)
    _circle(fig, 47, 25, 6, width=MAIN_LINE_WIDTH)
    _circle(fig, 47, 25, 2, width=MINOR_LINE_WIDTH)

    for left in (True, False):
        hoop_x = 5.25 if left else 88.75
        baseline = 0 if left else 94
        ft_x = 19 if left else 75
        lane_x0, lane_x1 = (0, 19) if left else (75, 94)
        direction = 1 if left else -1

        # Lane and free-throw semicircles.
        _rect(fig, lane_x0, 17, lane_x1, 33, width=MAIN_LINE_WIDTH)
        _arc(fig, ft_x, 25, 6,
             -pi/2 if left else pi/2,
             pi/2 if left else 3*pi/2, width=MAIN_LINE_WIDTH)
        _arc(fig, ft_x, 25, 6,
             pi/2 if left else -pi/2,
             3*pi/2 if left else pi/2, width=MINOR_LINE_WIDTH, dash="dash")

        for distance in (7, 8, 11, 14):
            hx = baseline + direction * distance
            for y0, y1 in ((16.3, 17), (33, 33.7)):
                _line(fig, hx, y0, hx, y1, width=MINOR_LINE_WIDTH)

        board_x = 4 if left else 90
        _line(fig, board_x, 22, board_x, 28, width=3)
        _circle(fig, hoop_x, 25, 0.75, color=RIM, width=2.8)
        _arc(fig, hoop_x, 25, 4,
             -pi/2 if left else pi/2,
             pi/2 if left else 3*pi/2, width=MAIN_LINE_WIDTH)

        # NBA-style three-point arc, with straight lines 3 ft from each sideline.
        radius = 23.75
        theta = asin(22 / radius)
        edge_x = hoop_x + direction * sqrt(radius**2 - 22**2)
        _line(fig, baseline, 3, edge_x, 3, width=MAIN_LINE_WIDTH)
        _line(fig, baseline, 47, edge_x, 47, width=MAIN_LINE_WIDTH)
        _arc(fig, hoop_x, 25, radius,
             -theta if left else pi-theta,
             theta if left else pi+theta, width=MAIN_LINE_WIDTH)

        # End-of-court sideline hash marks.
        marker_x = baseline + direction*28
        _line(fig, marker_x, 0, marker_x, 3, width=MINOR_LINE_WIDTH)
        _line(fig, marker_x, 47, marker_x, 50, width=MINOR_LINE_WIDTH)

    # Explicitly close all four sides of the playable area over other markings.
    _draw_playing_boundary(fig)

    outer = margin + 0.5
    fig.update_xaxes(
        range=[-outer, COURT_LENGTH_FT + outer],
        visible=False, fixedrange=True, constrain="domain",
        showgrid=False, zeroline=False,
    )
    fig.update_yaxes(
        range=[-outer, COURT_WIDTH_FT + outer],
        visible=False, fixedrange=True,
        scaleanchor="x", scaleratio=1, constrain="domain",
        showgrid=False, zeroline=False,
    )
    fig.update_layout(
        height=510, autosize=True,
        margin=dict(l=10, r=10, t=10, b=10),
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hovermode="closest", dragmode=False,
    )
    return fig

def court_figure(shots=None, tracking=None, *, show_heatmap=False):
    fig = draw_court(go.Figure())
    if shots is not None and len(shots):
        data = shots.copy()
        if show_heatmap:
            fig.add_trace(go.Histogram2dContour(
                x=data["x_ft"], y=data["y_ft"], nbinsx=18, nbinsy=12,
                contours=dict(coloring="heatmap"), colorscale="YlOrRd",
                opacity=.48, showscale=False, hoverinfo="skip",
                name="Shot location density"))
        color = data["made"].astype(int).map({0:"#C0392B",1:"#138D60"})
        fig.add_trace(go.Scatter(
            x=data["x_ft"], y=data["y_ft"], mode="markers",
            marker=dict(size=10,color=color,line=dict(width=1.2,color="white")),
            customdata=data[["player_id", "made"]].to_numpy(),
            hovertemplate="Player: %{customdata[0]}<br>Made: %{customdata[1]}<br>x: %{x:.1f} ft, y: %{y:.1f} ft<extra></extra>",
            name="Synthetic shots"))
    if tracking is not None and len(tracking):
        data = tracking.copy()
        colors = data["team_id"].astype(str).map({"DEM_A":"#1769B4", "DEM_B":"#D27A25"}).fillna("#654F9B")
        fig.add_trace(go.Scatter(
            x=data["x_ft"], y=data["y_ft"], mode="markers+text",
            text=data["entity_id"], textposition="top center",
            marker=dict(size=13,color=colors,line=dict(color="white",width=1)),
            hovertemplate="Entity: %{text}<br>x: %{x:.1f} ft, y: %{y:.1f} ft<extra></extra>",
            name="Synthetic positions"))
    return fig
