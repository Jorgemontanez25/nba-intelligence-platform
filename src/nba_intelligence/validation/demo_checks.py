import csv
import json
from collections import Counter
from pathlib import Path


def read_rows(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def validate_demo(folder: Path) -> dict:
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    if manifest["permission"] != "synthetic":
        raise ValueError("Demo must use synthetic data only")
    events = read_rows(folder / "events.csv")
    shots = read_rows(folder / "shots.csv")
    tracking = read_rows(folder / "tracking.csv")
    players = read_rows(folder / "players.csv")
    if len(events) != manifest["possession_count"] or len(events) != len(shots):
        raise ValueError("Event/shot count mismatch")
    if len(tracking) != len(events) * 10:
        raise ValueError("Expected ten synthetic player detections per snapshot")
    if len({x["player_id"] for x in players}) != 10:
        raise ValueError("Expected ten demo players")
    events_by_id = {e["event_id"]: e for e in events}
    if len(events_by_id) != len(events):
        raise ValueError("Duplicate event IDs")
    for shot in shots:
        event = events_by_id.get(shot["event_id"])
        if event is None or int(shot["points"]) != int(event["points"]):
            raise ValueError("Shot/event score mismatch")
        if not (0 <= float(shot["x_ft"]) <= 94 and 0 <= float(shot["y_ft"]) <= 50):
            raise ValueError("Shot outside court")
    for t in tracking:
        if not (0 <= float(t["x_ft"]) <= 94 and 0 <= float(t["y_ft"]) <= 50):
            raise ValueError("Tracking outside court")
    scores = Counter()
    for e in events:
        scores[e["offense_team_id"]] += int(e["points"])
    return {"status": "PASS", "events": len(events), "shots": len(shots),
            "tracking_rows": len(tracking), "synthetic_scores": dict(scores)}
