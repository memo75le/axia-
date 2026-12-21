"""JWT verification and organization membership authorization.

Only asymmetric RS256 tokens from the configured issuer/audience are accepted.
The JWT establishes identity; the database membership establishes the role.
"""
from dataclasses import dataclass
from uuid import UUID

import jwt
from fastapi import Depends, HTTPException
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
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
) -> Principal:
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise HTTPException(status_code=401, detail="Bearer token required", headers={"WWW-Authenticate": "Bearer"})
    if not settings.jwt_public_key or not settings.jwt_issuer or not settings.jwt_audience:
        raise HTTPException(status_code=503, detail="Identity provider is not configured")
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
    return Principal(
        identity_id=str(membership["identity_id"]),
        subject=subject,
        organization_id=organization_id,
        role=membership["role"],
    )


def require(permission: Permission):
    def dependency(principal: Principal = Depends(get_current_principal)) -> Principal:
        if not has_permission(principal.role, permission):
            raise HTTPException(status_code=403, detail="Insufficient permission")
        return principal
    return dependency
