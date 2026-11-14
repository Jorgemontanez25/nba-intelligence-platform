from nba_intelligence.core.config import DEMO_DIR
from nba_intelligence.validation.demo_checks import validate_demo

if __name__ == "__main__":
    print(validate_demo(DEMO_DIR))
