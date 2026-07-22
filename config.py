from pathlib import Path


APP_NAME = "DAC AUTO"
APP_TITLE = "DAC AUTO – Sistem za upravljanje prodajom vozila"

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"

DATABASE_NAME = "dac_auto.db"
DATABASE_PATH = DATA_DIR / DATABASE_NAME


def ensure_project_directories() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)