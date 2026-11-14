"""Generate reproducible synthetic data and create the local DuckDB database."""
from nba_intelligence.core.config import DEMO_DIR
from nba_intelligence.ingestion.demo import generate_demo
from nba_intelligence.validation.demo_checks import validate_demo

if __name__ == "__main__":
    print("Generating synthetic data:", generate_demo(DEMO_DIR))
    print("Validation:", validate_demo(DEMO_DIR))
    try:
        from nba_intelligence.database.loader import load_demo
    except ImportError as exc:
        print("DuckDB not installed; CSV demo created, database loading skipped:", exc)
    else:
        print("Loaded DuckDB:", load_demo())
