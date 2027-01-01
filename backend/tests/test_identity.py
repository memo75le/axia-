from datetime import datetime, timezone
import hashlib
import json
from types import SimpleNamespace

import pytest
from fastapi import HTTPException
from starlette.requests import Request

from app import identity
from app.config import settings
from app.core.authentication import get_current_principal


def _request(method="POST", cookie="axia_session=opaque; axia_csrf=csrf", csrf="csrf"):
    headers = [(b"cookie", cookie.encode("ascii"))]
    if csrf is not None:
        headers.append((b"x-csrf-token", csrf.encode("ascii")))
    scope = {
        "type": "http", "http_version": "1.1", "method": method,
        "scheme": "https", "path": "/api/v1/identity/organizations",
        "raw_path": b"/api/v1/identity/organizations", "query_string": b"",
        "headers": headers, "server": ("test", 443), "client": ("test", 1234),
    }
    return Request(scope)


def test_identity_config_does_not_claim_login_when_oidc_is_unconfigured(monkeypatch):
    monkeypatch.setattr(identity, "settings", SimpleNamespace(
        oidc_issuer="", oidc_client_id="", oidc_redirect_uri="", session_secret="",
        allow_registration=False, require_verified_email=True,
    ))
    result = identity.identity_config()
    assert result["login_available"] is False
    assert result["registration_available"] is False
    assert result["methods"] == []


def test_oidc_login_fails_closed_without_provider_configuration(monkeypatch):
    monkeypatch.setattr(identity, "settings", SimpleNamespace(
        oidc_issuer="", oidc_client_id="", oidc_redirect_uri="", session_secret="",
        allow_registration=False, require_verified_email=True,
    ))
    with pytest.raises(HTTPException) as error:
        identity.login()
    assert error.value.status_code == 503


def test_oidc_state_is_signed_and_round_trips(monkeypatch):
    monkeypatch.setattr(identity, "settings", SimpleNamespace(session_secret="test-only-secret"))
    payload = {"state": "state-value", "exp": int(datetime.now(timezone.utc).timestamp()) + 60}
    sealed = identity._seal_state(payload)
    assert identity._open_state(sealed) == payload


def test_oidc_state_rejects_tampering(monkeypatch):
    monkeypatch.setattr(identity, "settings", SimpleNamespace(session_secret="test-only-secret"))
    sealed = identity._seal_state({"state": "state-value", "exp": int(datetime.now(timezone.utc).timestamp()) + 60})
    tampered = sealed[:-1] + ("A" if sealed[-1] != "A" else "B")
    with pytest.raises(HTTPException) as error:
        identity._open_state(tampered)
    assert error.value.status_code == 400


def test_browser_session_requires_matching_stored_csrf_hash(monkeypatch):
    csrf_hash = hashlib.sha256(b"csrf").hexdigest()
    monkeypatch.setattr("app.core.authentication.db.find_identity_session", lambda token_hash: {
        "identity_id": "identity-1", "provider_subject": "subject-1",
        "organization_id": "00000000-0000-0000-0000-000000000002",
        "role": "owner", "csrf_hash": csrf_hash,
    })
    principal = get_current_principal(_request(), None)
    assert principal.identity_id == "identity-1"
    assert principal.role == "owner"


def test_browser_session_rejects_csrf_not_bound_to_session(monkeypatch):
    monkeypatch.setattr("app.core.authentication.db.find_identity_session", lambda token_hash: {
        "identity_id": "identity-1", "provider_subject": "subject-1",
        "organization_id": "00000000-0000-0000-0000-000000000002",
        "role": "owner", "csrf_hash": hashlib.sha256(b"actual").hexdigest(),
    })
    with pytest.raises(HTTPException) as error:
        get_current_principal(_request(cookie="axia_session=opaque; axia_csrf=csrf", csrf="csrf"), None)
    assert error.value.status_code == 403

def test_organization_invitation_is_admin_only_and_token_is_hashed(monkeypatch):
    from app.core.authentication import Principal
    calls = []
    monkeypatch.setattr(identity.db, "create_organization_invitation",
                        lambda org, email, role, token_hash, invited_by, expires: calls.append(
                            (org, email, role, token_hash, invited_by, expires)
                        ) or {"invitation_id": "invite-1", "expires_at": "2030-01-01T00:00:00+00:00"})
    payload = identity.InvitationInput(email="Client@Example.com", role_code="viewer")
    owner = Principal("identity-1", "subject-1", "org-1", "owner")
    result = identity.create_invitation("org-1", payload, owner)
    assert result["delivery"] == "manual_copy_required"
    assert result["token"]
    assert calls[0][1] == "client@example.com"
    assert calls[0][3] == hashlib.sha256(result["token"].encode()).hexdigest()


def test_organization_invitation_rejects_non_admin(monkeypatch):
    from app.core.authentication import Principal
    payload = identity.InvitationInput(email="client@example.com", role_code="viewer")
    viewer = Principal("identity-1", "subject-1", "org-1", "viewer")
    with pytest.raises(HTTPException) as error:
        identity.create_invitation("org-1", payload, viewer)
    assert error.value.status_code == 403


def test_invitation_acceptance_uses_hashed_one_time_token(monkeypatch):
    from app.core.authentication import Principal
    seen = []
    monkeypatch.setattr(identity.db, "accept_organization_invitation",
                        lambda token_hash, identity_id: seen.append((token_hash, identity_id))
                        or {"organization_id": "org-2", "role": "viewer"})
    result = identity.accept_invitation(
        identity.InvitationAcceptInput(token="one-time-invitation-token-value-long-enough"),
        Principal("identity-1", "subject-1", "org-1", "owner"),
    )
    assert result["accepted"] is True
    assert seen == [(hashlib.sha256(b"one-time-invitation-token-value-long-enough").hexdigest(), "identity-1")]

def test_customer_identity_database_lifecycle():
    import secrets
    from datetime import timedelta
    from uuid import uuid4
    import psycopg
    from app import db
    from app.config import settings

    suffix = uuid4().hex
    issuer = "https://identity.test/" + suffix
    email_a = "owner-" + suffix + "@example.test"
    email_b = "member-" + suffix + "@example.test"
    created_identity_ids = []
    created_org_ids = []
    try:
        owner = db.upsert_oidc_identity(
            issuer, "subject-owner-" + suffix, email_a, True, "AXIA Test Owner",
            "owner_" + suffix[:12], True, "company",
        )
        member = db.upsert_oidc_identity(
            issuer, "subject-member-" + suffix, email_b, True, "AXIA Test Member",
            "member_" + suffix[:12], True, "personal",
        )
        assert owner and member
        created_identity_ids.extend([owner["identity_id"], member["identity_id"]])
        created_org_ids.extend(item["organization_id"] for item in db.list_identity_organizations(member["identity_id"]))

        owner_orgs = db.list_identity_organizations(owner["identity_id"])
        company = next(item for item in owner_orgs if item["type"] == "company")
        created_org_ids.extend(item["organization_id"] for item in owner_orgs)
        assert company["status"] == "active"
        profile = db.get_identity_profile(owner["identity_id"])
        assert profile["email"] == email_a and profile["email_verified"] is True

        username = "axia_" + suffix[:16]
        updated = db.update_identity_profile(owner["identity_id"], "Updated Owner", username)
        assert updated["username"] == username

        token = secrets.token_urlsafe(32)
        expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
        invitation_hash = hashlib.sha256(token.encode()).hexdigest()
        invitation = db.create_organization_invitation(
            company["organization_id"], email_b, "viewer",
            invitation_hash, owner["identity_id"], expires_at,
        )
        assert db.has_valid_organization_invitation(invitation_hash, email_b) is True
        accepted = db.accept_organization_invitation(
            hashlib.sha256(token.encode()).hexdigest(), member["identity_id"],
        )
        assert accepted == {"organization_id": company["organization_id"], "role": "viewer"}
        assert db.has_valid_organization_invitation(invitation_hash, email_b) is False
        assert any(item["organization_id"] == company["organization_id"]
                   for item in db.list_identity_organizations(member["identity_id"]))

        request = db.request_platform_access(
            company["organization_id"], owner["identity_id"], "MP01",
            "Need access to the AXIA Finance development catalogue.",
        )
        assert request["status"] == "pending"
        access = db.list_platform_access(company["organization_id"])
        assert access["requests"][0]["platform_code"] == "MP01"

        session_token = secrets.token_urlsafe(48)
        csrf_token = secrets.token_urlsafe(32)
        db.create_identity_session(
            owner["identity_id"], owner["organization_id"],
            hashlib.sha256(session_token.encode()).hexdigest(),
            hashlib.sha256(csrf_token.encode()).hexdigest(),
            expires_at, "AXIA integration test",
        )
        session = db.find_identity_session(hashlib.sha256(session_token.encode()).hexdigest())
        assert session["identity_id"] == owner["identity_id"]
        assert session["csrf_hash"] == hashlib.sha256(csrf_token.encode()).hexdigest()
        db.revoke_identity_session(hashlib.sha256(session_token.encode()).hexdigest())
        assert db.find_identity_session(hashlib.sha256(session_token.encode()).hexdigest()) is None
    finally:
        with psycopg.connect(settings.database_url) as conn:
            with conn.cursor() as cur:
                if created_org_ids:
                    cur.execute(
                        "DELETE FROM axia.organizations WHERE id = ANY(%s::uuid[])",
                        (created_org_ids,),
                    )
                if created_identity_ids:
                    cur.execute(
                        "DELETE FROM axia.user_identities WHERE id = ANY(%s::uuid[])",
                        (created_identity_ids,),
                    )
            conn.commit()

def test_invited_login_keeps_bearer_invitation_out_of_authorization_url(monkeypatch):
    monkeypatch.setattr(identity, "settings", SimpleNamespace(
        oidc_issuer="https://id.example.test/realms/axia",
        oidc_client_id="axia-console",
        oidc_redirect_uri="https://axia.example.test/api/v1/identity/callback",
        session_secret="test-only-secret",
        environment="development",
    ))
    monkeypatch.setattr(identity, "_discovery", lambda: {
        "authorization_endpoint": "https://id.example.test/authorize"
    })
    token = "one-time-invitation-token-value-long-enough"
    response = identity.login_with_invitation(
        identity.LoginStartInput(profile_type="personal", invite_token=token)
    )
    body = json.loads(response.body)
    assert token not in body["authorization_url"]
    state_cookie = response.headers["set-cookie"]
    sealed = state_cookie.split("=", 1)[1].split(";", 1)[0]
    state = identity._open_state(sealed)
    assert state["invite_token"] == token
    assert "code_challenge_method=S256" in body["authorization_url"]
