"""
Loads environment variables and exposes typed config values.
All secrets and paths come from .env (never hardcoded).
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load .env from the project root (two levels up from this file)
_root = Path(__file__).resolve().parent.parent
load_dotenv(_root / ".env")


def _require(key: str) -> str:
    value = os.getenv(key)
    if not value:
        raise EnvironmentError(
            f"Required environment variable '{key}' is not set. "
            f"Copy .env.example to .env and fill in your values."
        )
    return value


# Database
DB_URL: str = os.getenv("DB_URL", "sqlite:///data/raw/local.db")

# API
API_BASE_URL: str = os.getenv("API_BASE_URL", "https://api.example.com")
API_KEY: str = os.getenv("API_KEY", "")

# DuckDB local cache
DUCKDB_PATH: str = os.getenv("DUCKDB_PATH", "data/processed/cache.duckdb")
