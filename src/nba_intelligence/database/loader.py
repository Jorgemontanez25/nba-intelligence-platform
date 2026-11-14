"""Load demo data into a local DuckDB file."""
from pathlib import Path
import duckdb
from nba_intelligence.core.config import DB_PATH, DEMO_DIR
from nba_intelligence.validation.demo_checks import validate_demo

TABLES = ["teams", "players", "games", "events", "shots", "tracking"]


def load_demo(demo_dir: Path = DEMO_DIR, db_path: Path = DB_PATH) -> Path:
    validate_demo(demo_dir)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    schema_path = Path(__file__).with_name("schema.sql")
    with duckdb.connect(str(db_path)) as con:
        con.execute(schema_path.read_text(encoding="utf-8"))
        con.execute("BEGIN TRANSACTION")
        try:
            for table in TABLES:
                csv_path = (demo_dir / f"{table}.csv").resolve()
                con.execute(f"DELETE FROM {table}")
                con.execute(f"INSERT INTO {table} SELECT * FROM read_csv_auto(?, header=true)", [str(csv_path)])
            con.execute("INSERT OR REPLACE INTO data_sources VALUES (?, ?, ?, ?)",
                        ["generated", "synthetic", True, "Deterministic fictional events"])
            con.execute("COMMIT")
        except Exception:
            con.execute("ROLLBACK")
            raise
    return db_path


def query_df(sql: str):
    if not DB_PATH.exists():
        raise FileNotFoundError("Run the bootstrap script to create synthetic data first")
    with duckdb.connect(str(DB_PATH), read_only=True) as con:
        return con.execute(sql).df()
