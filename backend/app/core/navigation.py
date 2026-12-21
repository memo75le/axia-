"""Role-filtered global navigation catalog."""

from .authorization import Permission, has_permission


GLOBAL_NAVIGATION = (
    {
        "key": "dashboard",
        "label": "Accueil / Dashboard",
        "icon": "home",
        "permission": Permission.PLATFORM_READ,
        "path": "/catalogue/",
    },
    {
        "key": "products",
        "label": "Produits / Services",
        "icon": "grid",
        "permission": Permission.PLATFORM_READ,
        "path": "/catalogue/",
    },
    {
        "key": "workspaces",
        "label": "Projets / Workspaces",
        "icon": "workspace",
        "permission": Permission.ORGANIZATION_READ,
        "path": None,
    },
    {
        "key": "analytics",
        "label": "Data / Analytique",
        "icon": "chart",
        "permission": Permission.AUDIT_READ,
        "path": None,
    },
    {
        "key": "workflows",
        "label": "Automatisations / Workflows",
        "icon": "workflow",
        "permission": Permission.AGENT_RUN,
        "path": None,
    },
    {
        "key": "security",
        "label": "Sécurité / Accès",
        "icon": "shield",
        "permission": Permission.ORGANIZATION_MANAGE,
        "path": None,
    },
    {
        "key": "operations",
        "label": "Opérations",
        "icon": "settings",
        "permission": None,
        "path": None,
        "children": (
            {
                "key": "billing",
                "label": "Facturation / Coûts",
                "icon": "currency",
                "permission": Permission.ORGANIZATION_MANAGE,
                "path": None,
            },
            {
                "key": "administration",
                "label": "Administration",
                "icon": "settings",
                "permission": Permission.SYSTEM_OPERATE,
                "path": None,
            },
            {
                "key": "support",
                "label": "Support / Tickets",
                "icon": "support",
                "permission": Permission.MEMBER_READ,
                "path": None,
            },
        ),
    },
)


def navigation_for_role(role: str) -> list[dict[str, object]]:
    visible = []
    for item in GLOBAL_NAVIGATION:
        children = item.get("children")
        if children is not None:
            allowed_children = [
                {key: value for key, value in child.items() if key != "permission"}
                for child in children
                if has_permission(role, child["permission"])
            ]
            if allowed_children:
                visible.append(
                    {
                        key: value
                        for key, value in item.items()
                        if key not in {"permission", "children"}
                    }
                    | {"children": allowed_children}
                )
            continue
        if has_permission(role, item["permission"]):
            visible.append(
                {key: value for key, value in item.items() if key != "permission"}
            )
    return visible
