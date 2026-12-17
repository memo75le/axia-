import pytest

from app.core.authorization import Permission, has_permission, require_permission
from app.core.navigation import navigation_for_role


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


def test_global_navigation_filters_items_by_role_and_keeps_three_levels_max():
    viewer_items = navigation_for_role("viewer")
    owner_items = navigation_for_role("owner")
    assert {item["key"] for item in viewer_items} == {
        "dashboard",
        "products",
        "workspaces",
    }
    assert {item["key"] for item in owner_items} >= {
        "dashboard",
        "products",
        "workspaces",
        "analytics",
        "workflows",
        "security",
        "operations",
    }
    assert len(owner_items) <= 7
    operations = next(item for item in owner_items if item["key"] == "operations")
    assert len(operations["children"]) <= 7
    assert all("permission" not in item for item in owner_items)
