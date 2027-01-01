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
        conn.commit()
    except Exception:
        conn.rollback()
        raise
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

def upsert_oidc_identity(auth_provider: str, subject: str, email: str | None,
                         email_verified: bool, display_name: str | None,
                         username: str | None, allow_registration: bool,
                         organization_type: str = "personal") -> dict | None:
    """Resolve an OIDC subject and create a personal organization on first signup."""
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id::text, status FROM axia.user_identities WHERE auth_provider=%s AND provider_subject=%s",
                (auth_provider, subject),
            )
            existing = cur.fetchone()
            if existing:
                if existing[1] != "active":
                    return None
                cur.execute(
                    """UPDATE axia.user_identities SET email=COALESCE(%s,email),
                       email_verified=%s, display_name=COALESCE(%s,display_name),
                       username=COALESCE(%s,username) WHERE id=%s::uuid RETURNING id::text""",
                    (email, email_verified, display_name, username, existing[0]),
                )
                identity_id = cur.fetchone()[0]
            else:
                if not allow_registration:
                    return None
                cur.execute(
                    """INSERT INTO axia.user_identities
                       (auth_provider,provider_subject,email,email_verified,display_name,username)
                       VALUES (%s,%s,%s,%s,%s,%s) RETURNING id::text""",
                    (auth_provider, subject, email, email_verified, display_name, username),
                )
                identity_id = cur.fetchone()[0]
                label = display_name or username or email or "Client AXIA"
                cur.execute(
                    """INSERT INTO axia.organizations
                       (legal_name,display_name,status,organization_type)
                       VALUES (%s,%s,'active','personal') RETURNING id::text""",
                    (label, label),
                )
                organization_id = cur.fetchone()[0]
                cur.execute(
                    """INSERT INTO axia.organization_memberships
                       (organization_id,user_identity_id,role_code)
                       VALUES (%s::uuid,%s::uuid,'owner')""",
                    (organization_id, identity_id),
                )
                if organization_type in {"company", "nonprofit", "public", "partner", "seller"}:
                    org_status = "active" if organization_type in {"company", "nonprofit"} else "pending"
                    org_label = label if organization_type == "company" else f"{label} — {organization_type}"
                    cur.execute(
                        """INSERT INTO axia.organizations
                           (legal_name,display_name,status,organization_type)
                           VALUES (%s,%s,%s,%s) RETURNING id::text""",
                        (org_label, org_label, org_status, organization_type),
                    )
                    extra_org_id = cur.fetchone()[0]
                    cur.execute(
                        """INSERT INTO axia.organization_memberships
                           (organization_id,user_identity_id,role_code)
                           VALUES (%s::uuid,%s::uuid,'owner')""",
                        (extra_org_id, identity_id),
                    )
            cur.execute(
                """SELECT org.id::text FROM axia.organizations org
                   JOIN axia.organization_memberships om ON om.organization_id=org.id
                   WHERE om.user_identity_id=%s::uuid AND org.status='active'
                   ORDER BY (org.organization_type='personal') DESC, org.created_at ASC LIMIT 1""",
                (identity_id,),
            )
            row = cur.fetchone()
            if row is None:
                return None
            return {"identity_id": identity_id, "organization_id": row[0]}


def create_identity_session(identity_id: str, organization_id: str, token_hash: str,
                            csrf_hash: str, expires_at, user_agent: str = "") -> None:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO axia.identity_sessions
                   (user_identity_id,organization_id,token_hash,csrf_hash,expires_at,user_agent)
                   VALUES (%s::uuid,%s::uuid,%s,%s,%s,%s)""",
                (identity_id, organization_id, token_hash, csrf_hash, expires_at, user_agent[:500]),
            )


def find_identity_session(token_hash: str) -> dict | None:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT s.user_identity_id::text, ui.provider_subject,
                          s.organization_id::text, om.role_code, s.csrf_hash
                   FROM axia.identity_sessions s
                   JOIN axia.user_identities ui ON ui.id=s.user_identity_id
                   JOIN axia.organizations org ON org.id=s.organization_id
                   JOIN axia.organization_memberships om
                     ON om.user_identity_id=s.user_identity_id AND om.organization_id=s.organization_id
                   WHERE s.token_hash=%s AND s.revoked_at IS NULL AND s.expires_at>NOW()
                     AND ui.status='active' AND org.status='active'""",
                (token_hash,),
            )
            row = cur.fetchone()
            if row is None:
                return None
            return {"identity_id": row[0], "provider_subject": row[1],
                    "organization_id": row[2], "role": row[3], "csrf_hash": row[4]}


def revoke_identity_session(token_hash: str) -> None:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE axia.identity_sessions SET revoked_at=NOW() WHERE token_hash=%s AND revoked_at IS NULL",
                (token_hash,),
            )


def list_identity_organizations(identity_id: str) -> list[dict]:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT org.id::text, org.display_name, org.organization_type,
                          om.role_code, org.status
                   FROM axia.organizations org JOIN axia.organization_memberships om
                     ON om.organization_id=org.id
                   WHERE om.user_identity_id=%s::uuid AND org.status IN ('active','pending')
                   ORDER BY org.created_at ASC""",
                (identity_id,),
            )
            return [dict(zip(("organization_id","name","type","role","status"), row))
                    for row in cur.fetchall()]


def create_customer_organization(identity_id: str, name: str, organization_type: str) -> dict:
    with connection() as conn:
        with conn.cursor() as cur:
            org_status = "active" if organization_type in {"company", "nonprofit"} else "pending"
            cur.execute(
                """INSERT INTO axia.organizations
                   (legal_name,display_name,status,organization_type)
                   VALUES (%s,%s,%s,%s) RETURNING id::text""",
                (name, name, org_status, organization_type),
            )
            organization_id = cur.fetchone()[0]
            cur.execute(
                """INSERT INTO axia.organization_memberships
                   (organization_id,user_identity_id,role_code)
                   VALUES (%s::uuid,%s::uuid,'owner')""",
                (organization_id, identity_id),
            )
            return {"organization_id": organization_id, "name": name,
                    "type": organization_type, "role": "owner", "status": org_status}


def set_session_organization(token_hash: str, identity_id: str, organization_id: str) -> bool:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """UPDATE axia.identity_sessions s SET organization_id=%s::uuid,last_seen_at=NOW()
                   WHERE s.token_hash=%s AND s.user_identity_id=%s::uuid
                     AND s.revoked_at IS NULL AND s.expires_at>NOW()
                     AND EXISTS (SELECT 1 FROM axia.organization_memberships om
                                 JOIN axia.organizations org ON org.id=om.organization_id
                                 WHERE om.organization_id=%s::uuid
                                   AND om.user_identity_id=%s::uuid AND org.status='active')
                   RETURNING s.id""",
                (organization_id, token_hash, identity_id, organization_id, identity_id),
            )
            return cur.fetchone() is not None


def request_platform_access(organization_id: str, identity_id: str,
                            platform_code: str, use_case: str) -> dict:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO axia.platform_access_requests
                   (organization_id,requested_by,platform_code,use_case)
                   VALUES (%s::uuid,%s::uuid,%s,%s)
                   RETURNING id::text,status,created_at""",
                (organization_id, identity_id, platform_code, use_case),
            )
            row = cur.fetchone()
            return {"request_id": row[0], "status": row[1], "created_at": row[2].isoformat()}


def list_platform_access(organization_id: str) -> dict:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT e.platform_code,e.plan_code,e.environment,e.status,e.approved_at
                   FROM axia.platform_entitlements e
                   WHERE e.organization_id=%s::uuid ORDER BY e.platform_code""",
                (organization_id,),
            )
            entitlements = [
                {"platform_code": row[0], "plan": row[1], "environment": row[2],
                 "status": row[3], "approved_at": row[4].isoformat() if row[4] else None}
                for row in cur.fetchall()
            ]
            cur.execute(
                """SELECT id::text,platform_code,use_case,status,created_at
                   FROM axia.platform_access_requests
                   WHERE organization_id=%s::uuid ORDER BY created_at DESC""",
                (organization_id,),
            )
            requests = [
                {"request_id": row[0], "platform_code": row[1], "use_case": row[2],
                 "status": row[3], "created_at": row[4].isoformat()}
                for row in cur.fetchall()
            ]
            return {"entitlements": entitlements, "requests": requests}

def create_organization_invitation(organization_id: str, email: str, role_code: str,
                                  token_hash: str, invited_by: str, expires_at) -> dict:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO axia.organization_invitations
                   (organization_id,email,role_code,token_hash,invited_by,expires_at)
                   VALUES (%s::uuid,%s,%s,%s,%s::uuid,%s)
                   RETURNING id::text,expires_at""",
                (organization_id, email.lower(), role_code, token_hash, invited_by, expires_at),
            )
            row = cur.fetchone()
            return {"invitation_id": row[0], "expires_at": row[1].isoformat()}


def accept_organization_invitation(token_hash: str, identity_id: str) -> dict | None:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT inv.id,inv.organization_id::text,inv.role_code
                   FROM axia.organization_invitations inv
                   JOIN axia.user_identities ui ON ui.id=%s::uuid
                   JOIN axia.organizations org ON org.id=inv.organization_id
                   WHERE inv.token_hash=%s AND inv.accepted_at IS NULL
                     AND inv.revoked_at IS NULL AND inv.expires_at>NOW()
                     AND ui.status='active' AND ui.email_verified=TRUE
                     AND lower(ui.email)=lower(inv.email) AND org.status='active'
                   FOR UPDATE OF inv""",
                (identity_id, token_hash),
            )
            row = cur.fetchone()
            if row is None:
                return None
            cur.execute(
                """INSERT INTO axia.organization_memberships
                   (organization_id,user_identity_id,role_code)
                   VALUES (%s,%s::uuid,%s)
                   ON CONFLICT (organization_id,user_identity_id)
                   DO UPDATE SET role_code=EXCLUDED.role_code""",
                (row[1], identity_id, row[2]),
            )
            cur.execute(
                "UPDATE axia.organization_invitations SET accepted_at=NOW() WHERE id=%s",
                (row[0],),
            )
            return {"organization_id": row[1], "role": row[2]}


def list_organization_invitations(organization_id: str) -> list[dict]:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT id::text,email,role_code,expires_at,accepted_at,revoked_at,created_at
                   FROM axia.organization_invitations
                   WHERE organization_id=%s::uuid ORDER BY created_at DESC""",
                (organization_id,),
            )
            return [
                {"invitation_id": row[0], "email": row[1], "role": row[2],
                 "expires_at": row[3].isoformat(), "accepted_at": row[4].isoformat() if row[4] else None,
                 "revoked_at": row[5].isoformat() if row[5] else None,
                 "created_at": row[6].isoformat()}
                for row in cur.fetchall()
            ]


def revoke_organization_invitation(organization_id: str, invitation_id: str) -> bool:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """UPDATE axia.organization_invitations SET revoked_at=NOW()
                   WHERE id=%s::uuid AND organization_id=%s::uuid
                     AND accepted_at IS NULL AND revoked_at IS NULL
                   RETURNING id""",
                (invitation_id, organization_id),
            )
            return cur.fetchone() is not None

def get_identity_profile(identity_id: str) -> dict | None:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT id::text,email,email_verified,phone_number,phone_verified,
                          display_name,username,status
                   FROM axia.user_identities WHERE id=%s::uuid""",
                (identity_id,),
            )
            row = cur.fetchone()
            if row is None:
                return None
            return dict(zip(("identity_id","email","email_verified","phone_number",
                             "phone_verified","display_name","username","status"), row))


def update_identity_profile(identity_id: str, display_name: str, username: str | None) -> dict:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """UPDATE axia.user_identities
                   SET display_name=%s,username=%s
                   WHERE id=%s::uuid AND status='active'
                   RETURNING id::text,email,email_verified,phone_number,phone_verified,
                             display_name,username,status""",
                (display_name, username, identity_id),
            )
            row = cur.fetchone()
            if row is None:
                raise LookupError("identity not found or inactive")
            return dict(zip(("identity_id","email","email_verified","phone_number",
                             "phone_verified","display_name","username","status"), row))

def has_valid_organization_invitation(token_hash: str, email: str) -> bool:
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT EXISTS (
                     SELECT 1 FROM axia.organization_invitations inv
                     JOIN axia.organizations org ON org.id=inv.organization_id
                     WHERE inv.token_hash=%s AND lower(inv.email)=lower(%s)
                       AND inv.accepted_at IS NULL AND inv.revoked_at IS NULL
                       AND inv.expires_at>NOW() AND org.status='active'
                   )""",
                (token_hash, email),
            )
            return bool(cur.fetchone()[0])


def is_platform_admin(identity_id: str) -> bool:
    """Customer organization roles never imply global AXIA platform administration."""
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT EXISTS (
                     SELECT 1 FROM axia.platform_admins
                     WHERE user_identity_id=%s::uuid AND revoked_at IS NULL
                   )""",
                (identity_id,),
            )
            return bool(cur.fetchone()[0])


def list_platform_access_requests(status: str = "pending", limit: int = 100) -> list[dict]:
    """List global platform access requests for an explicitly provisioned AXIA admin."""
    safe_limit = max(1, min(int(limit), 200))
    with connection() as conn:
        with conn.cursor() as cur:
            sql = """SELECT r.id::text, r.organization_id::text, org.display_name,
                            r.requested_by::text, COALESCE(ui.display_name, ui.email, ''),
                            r.platform_code, p.name, r.use_case, r.status,
                            r.created_at, r.reviewed_at, r.review_note
                     FROM axia.platform_access_requests r
                     JOIN axia.organizations org ON org.id=r.organization_id
                     JOIN axia.user_identities ui ON ui.id=r.requested_by
                     JOIN axia.platform_catalog p ON p.code=r.platform_code"""
            params: list = []
            if status != "all":
                sql += " WHERE r.status=%s"
                params.append(status)
            sql += " ORDER BY r.created_at ASC, r.id ASC LIMIT %s"
            params.append(safe_limit)
            cur.execute(sql, tuple(params))
            columns = (
                "request_id", "organization_id", "organization_name",
                "requested_by", "requester_name", "platform_code",
                "platform_name", "use_case", "status", "created_at",
                "reviewed_at", "review_note",
            )
            return [
                {
                    **dict(zip(columns, row)),
                    "created_at": row[9].isoformat(),
                    "reviewed_at": row[10].isoformat() if row[10] else None,
                }
                for row in cur.fetchall()
            ]


def review_platform_access_request(
    request_id: str,
    reviewer_identity_id: str,
    decision: str,
    note: str = "",
) -> dict | None:
    """Atomically decide one pending request and write an audit event."""
    from psycopg.types.json import Jsonb

    if decision not in {"approved", "rejected"}:
        raise ValueError("unsupported access decision")
    with connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """SELECT EXISTS (
                     SELECT 1 FROM axia.platform_admins
                     WHERE user_identity_id=%s::uuid AND revoked_at IS NULL
                   )""",
                (reviewer_identity_id,),
            )
            if not cur.fetchone()[0]:
                raise PermissionError("AXIA platform administrator access required")
            cur.execute(
                """SELECT organization_id::text, platform_code, status
                   FROM axia.platform_access_requests
                   WHERE id=%s::uuid FOR UPDATE""",
                (request_id,),
            )
            row = cur.fetchone()
            if row is None or row[2] != "pending":
                return None
            organization_id, platform_code = row[0], row[1]
            cur.execute(
                """UPDATE axia.platform_access_requests
                   SET status=%s, reviewed_by=%s::uuid, reviewed_at=NOW(), review_note=%s
                   WHERE id=%s::uuid AND status='pending'
                   RETURNING id::text, reviewed_at""",
                (decision, reviewer_identity_id, note[:1000], request_id),
            )
            updated = cur.fetchone()
            if updated is None:
                return None
            entitlement_status = None
            if decision == "approved":
                cur.execute(
                    """INSERT INTO axia.platform_entitlements
                         (organization_id, platform_code, plan_code, environment,
                          status, approved_by, approved_at)
                       VALUES (%s::uuid, %s, 'free', 'production',
                               'active', %s::uuid, NOW())
                       ON CONFLICT (organization_id, platform_code, environment)
                       DO UPDATE SET status='active', approved_by=EXCLUDED.approved_by,
                                     approved_at=NOW()
                       RETURNING status""",
                    (organization_id, platform_code, reviewer_identity_id),
                )
                entitlement_status = cur.fetchone()[0]
            cur.execute(
                """INSERT INTO axia.audit_events
                     (organization_id, actor_identity_id, event_type,
                      resource_type, resource_id, metadata)
                   VALUES (%s::uuid, %s::uuid, %s, 'platform_access_request', %s, %s)""",
                (
                    organization_id, reviewer_identity_id,
                    "platform_access." + decision, request_id,
                    Jsonb({"platform_code": platform_code, "note": note[:1000]}),
                ),
            )
            return {
                "request_id": updated[0],
                "organization_id": organization_id,
                "platform_code": platform_code,
                "status": decision,
                "reviewed_at": updated[1].isoformat(),
                "entitlement_status": entitlement_status,
            }
