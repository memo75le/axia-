"""Small synchronous PostgreSQL adapter; no implicit schema creation."""
from contextlib import contextmanager
import psycopg
from .config import settings

@contextmanager
def connection():
    if not settings.database_url:
        raise RuntimeError("DATABASE_URL is not configured")
    conn = psycopg.connect(settings.database_url, connect_timeout=3)
    try:
        yield conn
    finally:
        conn.close()

def check_database() -> bool:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1")
            return cur.fetchone() == (1,)

def list_platforms() -> list[dict]:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT code, name, description, lifecycle_status FROM axia.platform_catalog ORDER BY code")
            return [dict(zip(("code", "name", "description", "status"), row)) for row in cur.fetchall()]
