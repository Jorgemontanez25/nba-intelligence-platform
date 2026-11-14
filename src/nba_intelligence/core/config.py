from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = Path(os.environ.get("NBA_DATA_DIR", str(ROOT / "data"))).expanduser().resolve()
DEMO_DIR = DATA_DIR / "synthetic"
DB_PATH = DATA_DIR / "curated" / "nba_intelligence.duckdb"
