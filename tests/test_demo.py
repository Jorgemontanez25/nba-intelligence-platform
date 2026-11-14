import csv
import pytest
from nba_intelligence.ingestion.demo import generate_demo
from nba_intelligence.validation.demo_checks import validate_demo, read_rows

def test_repeatable_demo(tmp_path):
    a, b = tmp_path / "a", tmp_path / "b"
    generate_demo(a)
    generate_demo(b)
    assert (a / "events.csv").read_bytes() == (b / "events.csv").read_bytes()
    assert validate_demo(a)["status"] == "PASS"

def test_score_corruption_detected(tmp_path):
    generate_demo(tmp_path)
    p = tmp_path / "shots.csv"
    with p.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    rows[0]["points"] = str(int(rows[0]["points"]) + 1)
    with p.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    with pytest.raises(ValueError, match="Shot/event score"):
        validate_demo(tmp_path)
