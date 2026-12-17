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


def find_membership(auth_provider: str, provider_subject: str, organization_id: str) -> dict | None:
    """Resolve a verified external identity to its active organization role."""
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT ui.id::text, om.role_code
                FROM axia.user_identities AS ui
                JOIN axia.organization_memberships AS om
                  ON om.user_identity_id = ui.id
                JOIN axia.organizations AS org
                  ON org.id = om.organization_id
                WHERE ui.auth_provider = %s
                  AND ui.provider_subject = %s
                  AND om.organization_id = %s::uuid
                  AND org.status = 'active'
                """,
                (auth_provider, provider_subject, organization_id),
            )
            row = cur.fetchone()
            if row is None:
                return None
            return {"identity_id": row[0], "role": row[1]}
