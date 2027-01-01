"""AXIA ID: OIDC login, secure sessions and customer organization access."""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import re
import secrets
from datetime import datetime, timedelta, timezone
from urllib.parse import urlencode

import httpx
import jwt
from fastapi import APIRouter, Depends, HTTPException, Request, Response
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel, Field

from . import db
from .config import settings
from .core.authentication import Principal, get_current_principal

router = APIRouter(prefix="/api/v1/identity", tags=["AXIA ID"])
SESSION_COOKIE = "axia_session"
CSRF_COOKIE = "axia_csrf"
STATE_COOKIE = "axia_oidc_state"


class LoginStartInput(BaseModel):
    profile_type: str = "personal"
    invite_token: str = Field(min_length=32, max_length=256)


class ProfileInput(BaseModel):
    display_name: str = Field(min_length=2, max_length=100)
    username: str | None = Field(default=None, min_length=3, max_length=30, pattern="^[a-zA-Z0-9_]+$")


class OrganizationInput(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    organization_type: str = Field(default="company", pattern="^(company|nonprofit|public|partner|seller)$")


class OrganizationSwitchInput(BaseModel):
    organization_id: str = Field(min_length=36, max_length=36)


class InvitationInput(BaseModel):
    email: str = Field(min_length=5, max_length=254)
    role_code: str = Field(default="viewer", pattern="^(admin|operator|viewer)$")


class InvitationAcceptInput(BaseModel):
    token: str = Field(min_length=32, max_length=256)


class PlatformAccessInput(BaseModel):
    platform_code: str = Field(pattern="^MP[0-9]{2}$")
    use_case: str = Field(min_length=10, max_length=2000)


def _oidc_ready() -> bool:
    return bool(settings.oidc_issuer and settings.oidc_client_id
                and settings.oidc_redirect_uri and settings.session_secret)


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _unb64(value: str) -> bytes:
    return base64.urlsafe_b64decode(value + "=" * (-len(value) % 4))


def _seal_state(payload: dict) -> str:
    raw = _b64(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
    signature = hmac.new(settings.session_secret.encode("utf-8"), raw.encode("ascii"), hashlib.sha256).digest()
    return raw + "." + _b64(signature)


def _open_state(value: str) -> dict:
    try:
        raw, signature = value.split(".", 1)
        expected = hmac.new(settings.session_secret.encode("utf-8"), raw.encode("ascii"), hashlib.sha256).digest()
        if not hmac.compare_digest(expected, _unb64(signature)):
            raise ValueError("invalid signature")
        payload = json.loads(_unb64(raw))
        if int(payload["exp"]) < int(datetime.now(timezone.utc).timestamp()):
            raise ValueError("expired state")
        return payload
    except (ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=400, detail="Invalid or expired OIDC state") from exc


def _discovery() -> dict:
    if not _oidc_ready():
        raise HTTPException(status_code=503, detail="AXIA ID OIDC is not configured")
    url = settings.oidc_issuer + "/.well-known/openid-configuration"
    try:
        response = httpx.get(url, timeout=8.0, follow_redirects=False)
        response.raise_for_status()
        metadata = response.json()
    except (httpx.HTTPError, ValueError) as exc:
        raise HTTPException(status_code=503, detail="Identity provider discovery failed") from exc
    if metadata.get("issuer", "").rstrip("/") != settings.oidc_issuer:
        raise HTTPException(status_code=503, detail="Identity provider issuer mismatch")
    for key in ("authorization_endpoint", "token_endpoint", "jwks_uri"):
        if not metadata.get(key):
            raise HTTPException(status_code=503, detail="Identity provider metadata is incomplete")
    return metadata


@router.get("/config")
def identity_config():
    ready = _oidc_ready()
    return {
        "provider": "oidc" if ready else None,
        "registration": "open" if ready and settings.allow_registration else "invitation_only",
        "login_available": ready,
        "registration_available": ready and settings.allow_registration,
        "verified_email_required": settings.require_verified_email,
        "methods": ["oidc"] if ready else [],
    }


def _start_oidc_login(profile_type: str, invite_token: str | None = None):
    if invite_token is not None and not 32 <= len(invite_token) <= 256:
        raise HTTPException(status_code=422, detail="Invalid invitation token length")
    if profile_type not in {"personal", "developer", "company", "nonprofit", "public", "partner", "seller"}:
        raise HTTPException(status_code=422, detail="Unsupported customer profile type")
    organization_type = "personal" if profile_type in {"personal", "developer"} else profile_type
    metadata = _discovery()
    state = secrets.token_urlsafe(32)
    nonce = secrets.token_urlsafe(32)
    verifier = secrets.token_urlsafe(64)
    challenge = _b64(hashlib.sha256(verifier.encode("ascii")).digest())
    sealed = _seal_state({
        "state": state, "nonce": nonce, "verifier": verifier,
        "profile_type": organization_type, "invite_token": invite_token,
        "exp": int(datetime.now(timezone.utc).timestamp()) + 600,
    })
    query = urlencode({
        "client_id": settings.oidc_client_id, "response_type": "code",
        "scope": "openid profile email", "redirect_uri": settings.oidc_redirect_uri,
        "state": state, "nonce": nonce, "code_challenge": challenge,
        "code_challenge_method": "S256",
    })
    return metadata["authorization_endpoint"] + "?" + query, sealed


@router.get("/login")
def login(profile_type: str = "personal"):
    authorization_url, sealed = _start_oidc_login(profile_type)
    response = RedirectResponse(authorization_url, status_code=302)
    response.set_cookie(STATE_COOKIE, sealed, max_age=600, httponly=True,
                        secure=settings.environment != "development", samesite="lax", path="/api/v1/identity")
    return response


@router.post("/login")
def login_with_invitation(payload: LoginStartInput):
    authorization_url, sealed = _start_oidc_login(payload.profile_type, payload.invite_token)
    response = JSONResponse({"authorization_url": authorization_url})
    response.set_cookie(STATE_COOKIE, sealed, max_age=600, httponly=True,
                        secure=settings.environment != "development", samesite="lax", path="/api/v1/identity")
    return response

@router.get("/callback")
def callback(request: Request, code: str | None = None, state: str | None = None,
             error: str | None = None):
    if error:
        raise HTTPException(status_code=401, detail="Identity provider rejected sign-in")
    if not code or not state:
        raise HTTPException(status_code=400, detail="OIDC code and state are required")
    sealed = request.cookies.get(STATE_COOKIE)
    if not sealed:
        raise HTTPException(status_code=400, detail="OIDC state cookie is missing")
    payload = _open_state(sealed)
    if not hmac.compare_digest(str(payload.get("state", "")), state):
        raise HTTPException(status_code=400, detail="OIDC state mismatch")
    metadata = _discovery()
    token_payload = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": settings.oidc_redirect_uri,
        "client_id": settings.oidc_client_id,
        "code_verifier": payload["verifier"],
    }
    if settings.oidc_client_secret:
        token_payload["client_secret"] = settings.oidc_client_secret
    try:
        token_response = httpx.post(metadata["token_endpoint"], data=token_payload,
                                    headers={"Accept": "application/json"}, timeout=10.0,
                                    follow_redirects=False)
        token_response.raise_for_status()
        token_data = token_response.json()
        id_token = token_data["id_token"]
        signing_key = jwt.PyJWKClient(metadata["jwks_uri"], timeout=8).get_signing_key_from_jwt(id_token)
        claims = jwt.decode(
            id_token, signing_key.key, algorithms=["RS256"],
            issuer=settings.oidc_issuer, audience=settings.oidc_client_id,
            options={"require": ["exp", "iat", "sub", "iss", "aud"]},
        )
    except (httpx.HTTPError, ValueError, KeyError, jwt.PyJWTError) as exc:
        raise HTTPException(status_code=401, detail="OIDC token validation failed") from exc
    if not hmac.compare_digest(str(claims.get("nonce", "")), str(payload["nonce"])):
        raise HTTPException(status_code=401, detail="OIDC nonce mismatch")
    email = claims.get("email")
    email_verified = claims.get("email_verified") is True
    if settings.require_verified_email and not email_verified:
        raise HTTPException(status_code=403, detail="A verified email address is required")
    invite_token = payload.get("invite_token")
    invite_hash = hashlib.sha256(invite_token.encode()).hexdigest() if invite_token else None
    invited_signup = bool(invite_hash and email and email_verified
                          and db.has_valid_organization_invitation(invite_hash, email))
    if invite_hash and not invited_signup and not settings.allow_registration:
        raise HTTPException(status_code=403, detail="Invitation is invalid, expired or not addressed to this verified email")
    identity = db.upsert_oidc_identity(
        auth_provider=settings.oidc_issuer, subject=claims["sub"],
        email=email, email_verified=email_verified,
        display_name=claims.get("name") or claims.get("preferred_username"),
        username=claims.get("preferred_username"),
        allow_registration=settings.allow_registration or invited_signup,
        organization_type=payload.get("profile_type", "personal"),
    )
    if identity is None:
        raise HTTPException(status_code=403, detail="Registration is closed or this identity is suspended")
    if invited_signup and db.accept_organization_invitation(invite_hash, identity["identity_id"]) is None:
        raise HTTPException(status_code=403, detail="Invitation is invalid, expired, revoked or not addressed to this verified email")
    session_token = secrets.token_urlsafe(48)
    csrf_token = secrets.token_urlsafe(32)
    expires_at = datetime.now(timezone.utc) + timedelta(seconds=settings.session_ttl_seconds)
    db.create_identity_session(
        identity["identity_id"], identity["organization_id"],
        hashlib.sha256(session_token.encode()).hexdigest(),
        hashlib.sha256(csrf_token.encode()).hexdigest(),
        expires_at, request.headers.get("user-agent", ""),
    )
    response = RedirectResponse(settings.console_url, status_code=303)
    secure = settings.environment != "development"
    response.set_cookie(SESSION_COOKIE, session_token, max_age=settings.session_ttl_seconds,
                        httponly=True, secure=secure, samesite="lax", path="/")
    response.set_cookie(CSRF_COOKIE, csrf_token, max_age=settings.session_ttl_seconds,
                        httponly=False, secure=secure, samesite="lax", path="/")
    response.delete_cookie(STATE_COOKIE, path="/api/v1/identity")
    return response


@router.post("/logout")
def logout(request: Request, response: Response, principal: Principal = Depends(get_current_principal)):
    token = request.cookies.get(SESSION_COOKIE)
    if token:
        db.revoke_identity_session(hashlib.sha256(token.encode()).hexdigest())
    response.delete_cookie(SESSION_COOKIE, path="/")
    response.delete_cookie(CSRF_COOKIE, path="/")
    return {"logged_out": True}


@router.get("/me")
def current_identity(principal: Principal = Depends(get_current_principal)):
    return {
        "identity_id": principal.identity_id,
        "organization_id": principal.organization_id,
        "role": principal.role,
        "profile": db.get_identity_profile(principal.identity_id),
        "organizations": db.list_identity_organizations(principal.identity_id),
    }


@router.put("/profile")
def update_profile(payload: ProfileInput, principal: Principal = Depends(get_current_principal)):
    try:
        return db.update_identity_profile(
            principal.identity_id, payload.display_name.strip(),
            payload.username.strip().lower() if payload.username else None,
        )
    except LookupError as exc:
        raise HTTPException(status_code=404, detail="Identity not found") from exc
    except Exception as exc:
        if getattr(exc, "sqlstate", None) == "23505":
            raise HTTPException(status_code=409, detail="This username is already in use") from exc
        raise HTTPException(status_code=503, detail="Profile update unavailable") from exc


@router.get("/organizations")
def organizations(principal: Principal = Depends(get_current_principal)):
    return {"items": db.list_identity_organizations(principal.identity_id)}


@router.post("/organizations", status_code=201)
def create_organization(payload: OrganizationInput, principal: Principal = Depends(get_current_principal)):
    return db.create_customer_organization(principal.identity_id, payload.name, payload.organization_type)


@router.post("/organizations/switch")
def switch_organization(payload: OrganizationSwitchInput, request: Request,
                        principal: Principal = Depends(get_current_principal)):
    token = request.cookies.get(SESSION_COOKIE)
    if not token:
        raise HTTPException(status_code=400, detail="Organization switching requires an AXIA browser session")
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    if not db.set_session_organization(token_hash, principal.identity_id, payload.organization_id):
        raise HTTPException(status_code=403, detail="No active membership in this organization")
    return {"organization_id": payload.organization_id, "switched": True}



@router.get("/organizations/{organization_id}/invitations")
def list_invitations(organization_id: str, principal: Principal = Depends(get_current_principal)):
    if organization_id != principal.organization_id or principal.role not in {"owner", "admin"}:
        raise HTTPException(status_code=403, detail="Organization administrator role required")
    return {"items": db.list_organization_invitations(organization_id)}


@router.post("/organizations/{organization_id}/invitations", status_code=201)
def create_invitation(organization_id: str, payload: InvitationInput,
                      principal: Principal = Depends(get_current_principal)):
    if organization_id != principal.organization_id or principal.role not in {"owner", "admin"}:
        raise HTTPException(status_code=403, detail="Organization administrator role required")
    email = payload.email.strip().lower()
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
        raise HTTPException(status_code=422, detail="A valid email address is required")
    raw_token = secrets.token_urlsafe(32)
    expires_at = datetime.now(timezone.utc) + timedelta(days=7)
    invitation = db.create_organization_invitation(
        organization_id, email, payload.role_code,
        hashlib.sha256(raw_token.encode()).hexdigest(),
        principal.identity_id, expires_at,
    )
    # Email delivery is not configured; return the one-time token only to the authorized inviter.
    return {**invitation, "token": raw_token, "delivery": "manual_copy_required"}


@router.post("/invitations/accept")
def accept_invitation(payload: InvitationAcceptInput,
                      principal: Principal = Depends(get_current_principal)):
    invitation = db.accept_organization_invitation(
        hashlib.sha256(payload.token.encode()).hexdigest(), principal.identity_id,
    )
    if invitation is None:
        raise HTTPException(status_code=404, detail="Invitation is invalid, expired, revoked or not addressed to this verified email")
    return {"accepted": True, **invitation}


@router.delete("/organizations/{organization_id}/invitations/{invitation_id}")
def revoke_invitation(organization_id: str, invitation_id: str,
                      principal: Principal = Depends(get_current_principal)):
    if organization_id != principal.organization_id or principal.role not in {"owner", "admin"}:
        raise HTTPException(status_code=403, detail="Organization administrator role required")
    if not db.revoke_organization_invitation(organization_id, invitation_id):
        raise HTTPException(status_code=404, detail="Invitation not found or already closed")
    return {"revoked": True, "invitation_id": invitation_id}


@router.get("/platform-access")
def platform_access(principal: Principal = Depends(get_current_principal)):
    return db.list_platform_access(principal.organization_id)


@router.post("/platform-access", status_code=201)
def request_platform_access(payload: PlatformAccessInput,
                            principal: Principal = Depends(get_current_principal)):
    return db.request_platform_access(
        principal.organization_id, principal.identity_id,
        payload.platform_code, payload.use_case,
    )


# The global review API is mounted under AXIA ID but uses a separate AXIA admin registry.
from .platform_access_admin import router as platform_access_admin_router
router.include_router(platform_access_admin_router)
