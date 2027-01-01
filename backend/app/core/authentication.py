"""JWT verification and organization membership authorization.

Only asymmetric RS256 tokens from the configured issuer/audience are accepted.
The JWT establishes identity; the database membership establishes the role.
"""
from dataclasses import dataclass
from uuid import UUID
import hashlib
import hmac

import jwt
from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from ..config import settings
from .. import db
from .authorization import Permission, has_permission

bearer = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class Principal:
    identity_id: str
    subject: str
    organization_id: str
    role: str


def get_current_principal(
    request: Request,
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
) -> Principal:
    # Bearer tokens remain supported for server-to-server clients.
    if credentials is not None and credentials.scheme.lower() == "bearer":
        if not settings.jwt_public_key or not settings.jwt_issuer or not settings.jwt_audience:
            raise HTTPException(status_code=503, detail="Bearer identity provider is not configured")
        try:
            claims = jwt.decode(
                credentials.credentials,
                settings.jwt_public_key,
                algorithms=["RS256"],
                issuer=settings.jwt_issuer,
                audience=settings.jwt_audience,
                options={"require": ["exp", "iat", "sub", "iss", "aud"]},
            )
            subject = claims["sub"]
            organization_id = str(UUID(claims["org_id"]))
        except (jwt.PyJWTError, KeyError, ValueError, TypeError):
            raise HTTPException(status_code=401, detail="Invalid access token", headers={"WWW-Authenticate": "Bearer"})
        try:
            membership = db.find_membership(settings.jwt_issuer, subject, organization_id)
        except Exception as exc:
            raise HTTPException(status_code=503, detail="Identity membership service unavailable") from exc
        if membership is None:
            raise HTTPException(status_code=403, detail="No active membership for this organization")
        return Principal(str(membership["identity_id"]), subject, organization_id, membership["role"])

    session_token = request.cookies.get("axia_session")
    if not session_token:
        raise HTTPException(status_code=401, detail="Authentication required")
    if request.method not in {"GET", "HEAD", "OPTIONS"}:
        csrf_cookie = request.cookies.get("axia_csrf", "")
        csrf_header = request.headers.get("x-csrf-token", "")
        if not csrf_cookie or not csrf_header or not hmac.compare_digest(csrf_cookie, csrf_header):
            raise HTTPException(status_code=403, detail="CSRF token required")
    try:
        session = db.find_identity_session(hashlib.sha256(session_token.encode("utf-8")).hexdigest())
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Identity session service unavailable") from exc
    if session is None:
        raise HTTPException(status_code=401, detail="Session expired or revoked")
    if request.method not in {"GET", "HEAD", "OPTIONS"}:
        expected_csrf = session.get("csrf_hash", "")
        actual_csrf = hashlib.sha256(request.cookies.get("axia_csrf", "").encode("utf-8")).hexdigest()
        if not expected_csrf or not hmac.compare_digest(expected_csrf, actual_csrf):
            raise HTTPException(status_code=403, detail="Invalid CSRF token")
    return Principal(
        identity_id=session["identity_id"],
        subject=session["provider_subject"],
        organization_id=session["organization_id"],
        role=session["role"],
    )


def require(permission: Permission):
    def dependency(principal: Principal = Depends(get_current_principal)) -> Principal:
        if not has_permission(principal.role, permission):
            raise HTTPException(status_code=403, detail="Insufficient permission")
        return principal
    return dependency
