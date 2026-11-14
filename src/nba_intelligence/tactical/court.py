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
WOOD_KEY = "#C68D55"
PAINT_LINE = "#FFF8E9"
RIM = "#D55436"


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


def draw_court(fig: go.Figure) -> go.Figure:
    """Draw a single, complete, realistic NBA-style court (94 x 50 feet)."""
    for x in range(0, 94, 4):
        fig.add_shape(type="rect", x0=x, x1=min(x+4,94), y0=0, y1=50,
                      line=dict(width=0), fillcolor=WOOD_ALT if (x//4)%2 else WOOD,
                      layer="below")
    for x in range(4, 94, 4):
        _line(fig, x, 0, x, 50, color="rgba(103,62,29,0.12)", width=.45)
    _rect(fig, 0, 0, 94, 50, width=3)
    _line(fig, 47, 0, 47, 50, width=2)
    _circle(fig, 47, 25, 6)
    _circle(fig, 47, 25, 2, width=1)
    for left in (True, False):
        hoop_x = 5.25 if left else 88.75
        baseline = 0 if left else 94
        ft_x = 19 if left else 75
        lane_x0, lane_x1 = (0, 19) if left else (75, 94)
        direction = 1 if left else -1
        fig.add_shape(type="rect", x0=lane_x0, y0=17, x1=lane_x1, y1=33,
                      fillcolor=WOOD_KEY, line=dict(width=0), layer="below")
        _rect(fig, lane_x0, 17, lane_x1, 33)
        _arc(fig, ft_x, 25, 6, -pi/2 if left else pi/2,
             pi/2 if left else 3*pi/2)
        _arc(fig, ft_x, 25, 6, pi/2 if left else -pi/2,
             3*pi/2 if left else pi/2, dash="dash")
        for distance in (7, 8, 11, 14):
            hx = baseline + direction * distance
            for y0, y1 in ((16.3, 17), (33, 33.7)):
                _line(fig, hx, y0, hx, y1, width=1)
        board_x = 4 if left else 90
        _line(fig, board_x, 22, board_x, 28, width=3)
        _circle(fig, hoop_x, 25, .75, color=RIM, width=3)
        _arc(fig, hoop_x, 25, 4, -pi/2 if left else pi/2,
             pi/2 if left else 3*pi/2)
        radius = 23.75
        theta = asin(22 / radius)
        edge_x = hoop_x + direction * sqrt(radius**2 - 22**2)
        _line(fig, baseline, 3, edge_x, 3)
        _line(fig, baseline, 47, edge_x, 47)
        _arc(fig, hoop_x, 25, radius,
             -theta if left else pi-theta,
             theta if left else pi+theta)
        marker_x = baseline + direction*28
        _line(fig, marker_x, 0, marker_x, 3, width=1.4)
        _line(fig, marker_x, 47, marker_x, 50, width=1.4)
    fig.update_xaxes(range=[-1,95], visible=False, fixedrange=True, constrain="domain")
    fig.update_yaxes(range=[-1,51], visible=False, fixedrange=True,
                     scaleanchor="x", scaleratio=1, constrain="domain")
    fig.update_layout(height=495, autosize=True, margin=dict(l=12,r=12,t=12,b=12),
                      showlegend=False, paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", hovermode="closest",
                      dragmode=False)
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
