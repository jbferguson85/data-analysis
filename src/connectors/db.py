"""
Relational database connector using SQLAlchemy.

Works with any SQLAlchemy-supported database: PostgreSQL, MySQL, SQLite, etc.
The connection string is read from DB_URL in .env.

Usage:
    from src.connectors.db import get_engine, query_df

    df = query_df("SELECT * FROM my_table LIMIT 100")
"""

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from src.config import DB_URL

_engine: Engine | None = None


def get_engine() -> Engine:
    """Return a cached SQLAlchemy engine."""
    global _engine
    if _engine is None:
        _engine = create_engine(DB_URL)
    return _engine


def query_df(sql: str, params: dict | None = None) -> pd.DataFrame:
    """Execute a SQL query and return the result as a DataFrame."""
    with get_engine().connect() as conn:
        return pd.read_sql(text(sql), conn, params=params or {})
