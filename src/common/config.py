from pathlib import Path
import os

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_DIR = PROJECT_ROOT / "config"


def get_environment():
    """Return the active application environment."""
    return os.getenv("ENVIRONMENT", "dev")


def load_config():
    """Load configuration for the active environment."""
    environment = get_environment()
    config_file = CONFIG_DIR / f"{environment}.yaml"

    if not config_file.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {config_file}"
        )

    with open(config_file, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)