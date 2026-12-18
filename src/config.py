"""Application configuration and .env loader."""

from __future__ import annotations

import os
import secrets
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"


def load_env_file(env_path: Path = ENV_PATH) -> None:
    """Load key=value pairs from .env into os.environ."""
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


load_env_file()


class Config:
    """Project paths and Flask server settings."""

    DATASET_DIR: Path = BASE_DIR / "dataset"
    MODELS_DIR: Path = BASE_DIR / "models"
    MODEL_PATH: Path = MODELS_DIR / "plant_disease_model.npz"

    SECRET_KEY: str = os.getenv("FLASK_SECRET_KEY") or secrets.token_hex(32)
    MAX_CONTENT_LENGTH: int = int(os.getenv("MAX_UPLOAD_MB", "16")) * 1024 * 1024

    HOST: str = os.getenv("FLASK_HOST", "127.0.0.1")
    PORT: int = int(os.getenv("FLASK_PORT", "5000"))
    DEBUG: bool = os.getenv("FLASK_DEBUG", "false").lower() == "true"
