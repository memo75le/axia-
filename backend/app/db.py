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
            cur.execute(
                "SELECT code, name, description, lifecycle_status "
                "FROM axia.platform_catalog ORDER BY code"
            )
            return [
                dict(zip(("code", "name", "description", "status"), row))
                for row in cur.fetchall()
            ]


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


def list_audit_events(organization_id: str, limit: int = 100) -> list[dict]:
    """Return audit events scoped to one organization, newest first."""
    safe_limit = max(1, min(int(limit), 200))
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, actor_identity_id::text, event_type, resource_type,
                       resource_id, occurred_at, metadata
                FROM axia.audit_events
                WHERE organization_id = %s::uuid
                ORDER BY occurred_at DESC, id DESC
                LIMIT %s
                """,
                (organization_id, safe_limit),
            )
            columns = (
                "id", "actor_identity_id", "event_type", "resource_type",
                "resource_id", "occurred_at", "metadata",
            )
            return [dict(zip(columns, row)) for row in cur.fetchall()]


def get_platform(code: str) -> dict | None:
    """Fetch one canonical platform by its stable MP code."""
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT code, name, description, lifecycle_status
                FROM axia.platform_catalog
                WHERE code = %s
                """,
                (code.upper(),),
            )
            row = cur.fetchone()
            if row is None:
                return None
            return dict(zip(("code", "name", "description", "status"), row))


def list_runtime_components() -> list[dict]:
    """List registered AXIA runtime components for AXIA Lab."""
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT component_key, component_type, display_name,
                       lifecycle_status, metadata, created_at, updated_at
                FROM axia.runtime_components
                ORDER BY component_type, component_key
                """
            )
            columns = (
                "component_key", "component_type", "display_name",
                "lifecycle_status", "metadata", "created_at", "updated_at",
            )
            return [dict(zip(columns, row)) for row in cur.fetchall()]


def upsert_runtime_component(
    component_key: str,
    component_type: str,
    display_name: str,
    lifecycle_status: str,
    metadata: dict,
) -> dict:
    """Create or update one component in the AXIA Lab registry."""
    from psycopg.types.json import Jsonb

    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO axia.runtime_components
                    (component_key, component_type, display_name, lifecycle_status, metadata)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (component_key) DO UPDATE SET
                    component_type = EXCLUDED.component_type,
                    display_name = EXCLUDED.display_name,
                    lifecycle_status = EXCLUDED.lifecycle_status,
                    metadata = EXCLUDED.metadata,
                    updated_at = NOW()
                RETURNING component_key, component_type, display_name,
                          lifecycle_status, metadata, created_at, updated_at
                """,
                (component_key, component_type, display_name, lifecycle_status, Jsonb(metadata)),
            )
            row = cur.fetchone()
            columns = (
                "component_key", "component_type", "display_name",
                "lifecycle_status", "metadata", "created_at", "updated_at",
            )
            return dict(zip(columns, row))
