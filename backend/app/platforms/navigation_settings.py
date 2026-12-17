"""Navigation and process-local settings for all canonical platforms."""

from dataclasses import asdict, dataclass
from threading import RLock

from pydantic import Field

from .base import DomainModel
from .domain_registry import DOMAIN_MODELS
from .implementation_registry import get_platform_implementation


class PlatformSettingsInput(DomainModel):
    display_name: str = Field(min_length=2, max_length=160)
    enabled: bool = False
    locale: str = Field(pattern=r"^[a-z]{2}(-[A-Z]{2})?$")
    notifications: bool = False
    notes: str = Field(default="", max_length=2_000)


@dataclass(frozen=True)
class PlatformSettings:
    platform_code: str
    display_name: str
    enabled: bool
    locale: str
    notifications: bool
    notes: str


class PlatformNavigationSettings:
    def __init__(self) -> None:
        self._lock = RLock()
        self._settings: dict[str, PlatformSettings] = {}
        for code in DOMAIN_MODELS:
            implementation = get_platform_implementation(code)
            self._settings[code] = PlatformSettings(
                platform_code=code,
                display_name=str(implementation["name"]),
                enabled=False,
                locale="fr",
                notifications=False,
                notes="",
            )

    def navigation(self, code: str) -> dict[str, object]:
        normalized = code.upper()
        if normalized not in DOMAIN_MODELS:
            raise KeyError(normalized)
        implementation = get_platform_implementation(normalized)
        settings = self.get(normalized)
        items = (
            {"key": "overview", "label": "Vue générale", "icon": "⌂", "path": "#overview", "status": "available", "permission": "platform:read"},
            {"key": "catalogue", "label": "Catalogue", "icon": "▦", "path": "#catalogue", "status": "planned", "permission": "platform:read"},
            {"key": "activity", "label": "Activité", "icon": "◷", "path": "#activity", "status": "planned", "permission": "audit:read"},
            {"key": "domain", "label": "Domaine", "icon": "◇", "path": "#domain", "status": "available", "permission": "platform:read"},
            {"key": "sandbox", "label": "Sandbox", "icon": "▣", "path": "#sandbox", "status": "development-only", "permission": "platform:read"},
            {"key": "history", "label": "Historique", "icon": "↶", "path": "#history", "status": "planned", "permission": "audit:read"},
            {"key": "settings", "label": "Paramètres", "icon": "⚙", "path": "#settings", "status": "available", "permission": "platform:read", "write_permission": "system:operate"},
        )
        return {
            "platform_code": normalized,
            "display_name": settings.display_name,
            "enabled": settings.enabled,
            "implementation_status": implementation["implementation_status"],
            "breadcrumbs": [
                {"label": "Accueil", "path": "/catalogue/"},
                {"label": "Plateformes", "path": "/catalogue/"},
                {"label": settings.display_name, "path": f"/catalogue/platform.html?code={normalized}"},
            ],
            "items": items,
            "settings_levels": [
                {"key": "personal", "label": "Personnel", "configurable": False},
                {"key": "project", "label": "Espace / Projet", "configurable": False},
                {"key": "organization", "label": "Organisation", "configurable": False},
                {"key": "system", "label": "Système", "configurable": False},
                {"key": "module", "label": "Module / Plateforme", "configurable": True},
            ],
        }

    def get(self, code: str) -> PlatformSettings:
        normalized = code.upper()
        with self._lock:
            try:
                return self._settings[normalized]
            except KeyError as exc:
                raise KeyError(normalized) from exc

    def update(self, code: str, payload: PlatformSettingsInput) -> PlatformSettings:
        normalized = code.upper()
        with self._lock:
            if normalized not in self._settings:
                raise KeyError(normalized)
            updated = PlatformSettings(
                platform_code=normalized,
                display_name=payload.display_name,
                enabled=payload.enabled,
                locale=payload.locale,
                notifications=payload.notifications,
                notes=payload.notes,
            )
            self._settings[normalized] = updated
            return updated


platform_navigation_settings = PlatformNavigationSettings()
