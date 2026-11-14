"""Demonstration KPIs. Do not interpret simplified event count as NBA possessions."""
import pandas as pd


def demo_team_summary(events: pd.DataFrame) -> pd.DataFrame:
    e = events.copy()
    e["points"] = pd.to_numeric(e["points"])
    result = e.groupby("offense_team_id", as_index=False).agg(
        points=("points", "sum"), demo_opportunities=("event_id", "count"))
    result["points_per_demo_opportunity"] = (result.points / result.demo_opportunities).round(3)
    return result


def demo_player_summary(events: pd.DataFrame) -> pd.DataFrame:
    e = events.copy()
    e["points"] = pd.to_numeric(e["points"])
    return e.groupby("player_id", as_index=False).agg(
        points=("points", "sum"), demo_shot_attempts=("event_id", "count"))
