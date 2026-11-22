import psycopg
from psycopg.rows import dict_row

from app.config import get_settings


def connect(autocommit: bool = True) -> psycopg.Connection:
    return psycopg.connect(get_settings().database_url, autocommit=autocommit, row_factory=dict_row)


def vec(v: list[float]) -> str:
    """pgvector text literal; use with %s::vector."""
    return "[" + ",".join(f"{x:.6f}" for x in v) + "]"
