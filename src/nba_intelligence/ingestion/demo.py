"""Deterministic, intentionally simplified synthetic basketball event generation.

Not NBA game footage, NBA statistics, or a reconstruction of a real game.
The examples show alternating scored/empty opportunities, substitution-free lineups,
and synthetic tracking samples. These events are not a complete official PBP schema.
"""
import csv
import json
import random
from pathlib import Path

TEAMS = [("DEM_A", "Demo Comets"), ("DEM_B", "Demo Meteors")]
PLAYERS = [(f"A{i}", "DEM_A", f"Comets Player {i}") for i in range(1, 6)] + [(f"B{i}", "DEM_B", f"Meteors Player {i}") for i in range(1, 6)]


def _write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        raise ValueError("At least one row is required")
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def generate_demo(folder: Path, seed: int = 42, possessions: int = 96) -> dict:
    if possessions < 2 or possessions % 2:
        raise ValueError("possessions must be even and >= 2")
    rng = random.Random(seed)
    folder.mkdir(parents=True, exist_ok=True)
    teams = [{"team_id": tid, "team_name": name} for tid, name in TEAMS]
    players = [{"player_id": pid, "team_id": tid, "player_name": name} for pid, tid, name in PLAYERS]
    games = [{"game_id": "DEMO-0001", "season": "Demo Season", "home_team_id": "DEM_A", "away_team_id": "DEM_B", "is_synthetic": 1}]
    events, shots, tracking = [], [], []
    for i in range(possessions):
        offense = "DEM_A" if i % 2 == 0 else "DEM_B"
        defense = "DEM_B" if offense == "DEM_A" else "DEM_A"
        shooter = rng.choice([p["player_id"] for p in players if p["team_id"] == offense])
        pts = rng.choices([0, 2, 3], weights=[52, 38, 10])[0]
        x, y = round(rng.uniform(3, 44), 2), round(rng.uniform(2, 48), 2)
        event_id = f"EVT-{i+1:04d}"
        elapsed_ms = 1000 + i * 29000
        period = min(4, int(elapsed_ms // 720000) + 1)
        period_ms = elapsed_ms - (period-1)*720000
        events.append({"event_id": event_id, "game_id": "DEMO-0001", "sequence": i+1,
                       "period": period, "period_clock_ms": max(0, 720000-period_ms),
                       "elapsed_ms": elapsed_ms, "offense_team_id": offense,
                       "defense_team_id": defense, "event_type": "SHOT_ATTEMPT",
                       "player_id": shooter, "points": pts, "possession_ends": 1})
        shots.append({"shot_id": f"SHOT-{i+1:04d}", "event_id": event_id,
                      "game_id": "DEMO-0001", "team_id": offense, "player_id": shooter,
                      "x_ft": x, "y_ft": y, "made": int(pts > 0),
                      "shot_value": 3 if pts == 3 else 2, "points": pts})
        frame_id = f"FRAME-{i+1:04d}"
        for j, p in enumerate(players):
            tracking.append({"frame_id": frame_id, "event_id": event_id,
                "timestamp_ms": elapsed_ms, "entity_id": p["player_id"],
                "team_id": p["team_id"], "x_ft": round(8+j*7+rng.random()*2, 2),
                "y_ft": round(6+(j%5)*9+rng.random()*2, 2), "confidence": 1.0})
    for filename, rows in [("teams.csv", teams), ("players.csv", players), ("games.csv", games),
                           ("events.csv", events), ("shots.csv", shots), ("tracking.csv", tracking)]:
        _write_csv(folder / filename, rows)
    manifest = {"name": "NBA Intelligence synthetic demo", "source": "generated",
                "permission": "synthetic", "can_redistribute": True, "seed": seed,
                "possession_count": possessions, "warning": "Fictional data; not NBA results or licensed tracking."}
    (folder / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest
