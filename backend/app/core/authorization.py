"""Explicit deny-by-default authorization policy for AXIA identities.

This module evaluates roles resolved from active organization memberships.
HTTP authentication and permission enforcement are wired in authentication.py
and the protected API routes. Production use still requires a real OIDC
provider, managed key rotation, and deployment security controls.
"""
from enum import StrEnum


class Permission(StrEnum):
    PLATFORM_READ = "platform:read"
    PLATFORM_MANAGE = "platform:manage"
    ORGANIZATION_READ = "organization:read"
    ORGANIZATION_MANAGE = "organization:manage"
    MEMBER_READ = "member:read"
    MEMBER_MANAGE = "member:manage"
    AUDIT_READ = "audit:read"
    SYSTEM_OPERATE = "system:operate"
    COMPONENT_READ = "component:read"
    COMPONENT_MANAGE = "component:manage"
    AGENT_READ = "agent:read"
    AGENT_RUN = "agent:run"


ROLE_PERMISSIONS: dict[str, frozenset[Permission]] = {
    "owner": frozenset(Permission),
    "admin": frozenset({
        Permission.PLATFORM_READ,
        Permission.PLATFORM_MANAGE,
        Permission.ORGANIZATION_READ,
        Permission.ORGANIZATION_MANAGE,
        Permission.MEMBER_READ,
        Permission.MEMBER_MANAGE,
        Permission.AUDIT_READ,
        Permission.COMPONENT_READ,
        Permission.COMPONENT_MANAGE,
        Permission.AGENT_READ,
        Permission.AGENT_RUN,
    }),
    "operator": frozenset({
        Permission.PLATFORM_READ,
        Permission.ORGANIZATION_READ,
        Permission.MEMBER_READ,
        Permission.AUDIT_READ,
        Permission.COMPONENT_READ,
        Permission.AGENT_READ,
    }),
    "viewer": frozenset({
        Permission.PLATFORM_READ,
        Permission.ORGANIZATION_READ,
    }),
}


def has_permission(role: str, permission: Permission | str) -> bool:
    """Return False for unknown roles or permissions (deny by default)."""
    try:
        normalized_permission = Permission(permission)
    except ValueError:
        return False
    return normalized_permission in ROLE_PERMISSIONS.get(role, frozenset())


def require_permission(role: str, permission: Permission | str) -> None:
    """Raise PermissionError when the role is not explicitly granted access."""
    if not has_permission(role, permission):
        raise PermissionError(f"Role '{role}' is not allowed to perform '{permission}'.")
