import pytest

from app.core.authorization import Permission, has_permission, require_permission


def test_owner_has_all_declared_permissions():
    assert all(has_permission("owner", permission) for permission in Permission)


def test_admin_can_manage_members_but_cannot_operate_system():
    assert has_permission("admin", Permission.MEMBER_MANAGE)
    assert not has_permission("admin", Permission.SYSTEM_OPERATE)


def test_operator_is_read_only_for_member_and_platform_resources():
    assert has_permission("operator", Permission.PLATFORM_READ)
    assert has_permission("operator", Permission.MEMBER_READ)
    assert not has_permission("operator", Permission.PLATFORM_MANAGE)
    assert not has_permission("operator", Permission.MEMBER_MANAGE)


def test_viewer_has_only_basic_read_permissions():
    assert has_permission("viewer", Permission.PLATFORM_READ)
    assert has_permission("viewer", Permission.ORGANIZATION_READ)
    assert not has_permission("viewer", Permission.AUDIT_READ)
    assert not has_permission("viewer", Permission.MEMBER_READ)


def test_unknown_role_and_permission_are_denied():
    assert not has_permission("superuser", Permission.SYSTEM_OPERATE)
    assert not has_permission("owner", "anything:everything")


def test_require_permission_raises_on_denial():
    with pytest.raises(PermissionError):
        require_permission("viewer", Permission.SYSTEM_OPERATE)
