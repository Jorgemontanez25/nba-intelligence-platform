import pandas as pd
from nba_intelligence.performance.kpis import demo_team_summary

def test_demo_team_summary():
    df = pd.DataFrame([{"event_id":"a", "offense_team_id":"A", "points":2},
                       {"event_id":"b", "offense_team_id":"A", "points":0}])
    result = demo_team_summary(df)
    assert result.iloc[0]["points"] == 2
    assert result.iloc[0]["points_per_demo_opportunity"] == 1.0
