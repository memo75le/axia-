"""Services sandbox génériques pour les 20 plateformes AXIA.

Chaque plateforme dispose d'un service en mémoire construit sur son contrat de domaine
(`backend/app/platforms/mpXX/domain.py`). Ces services :

- valident la charge utile avec le contrat Pydantic de la plateforme ;
- stockent les éléments uniquement en mémoire (aucune base durable) ;
- n'appellent aucun fournisseur ni service externe ;
- n'activent aucune opération réelle (paiement, action réglementée, communication externe) ;
- sont explicitement marqués ``real_world_operations_enabled = False``.

État : ``SPECIFIED`` / ``IMPLEMENTED`` au sens des gates de complétion — le code existe et est
testé (`backend/tests/test_platforms_sandbox_services.py`), aucune mise en production.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from threading import RLock
from typing import Any
from uuid import uuid4

from pydantic import ValidationError

from .domain_registry import DOMAIN_MODELS


class SandboxServiceError(ValueError):
    """Erreur de base d'un service sandbox de plateforme."""


class UnknownServiceItem(SandboxServiceError):
    """Élément inconnu dans le service sandbox."""


class DuplicateServiceItem(SandboxServiceError):
    """Identifiant déjà utilisé dans le service sandbox."""


class InvalidServicePayload(SandboxServiceError):
    """Charge utile refusée par le contrat de la plateforme."""

    def __init__(self, platform_code: str, details: list[dict[str, Any]]):
        self.platform_code = platform_code
        self.details = details
        super().__init__(f"{platform_code}: charge utile invalide")


@dataclass(frozen=True)
class ServiceItem:
    item_id: str
    platform_code: str
    component: str
    payload: dict[str, Any]
    created_at: datetime
    status: str = "sandbox"


class PlatformSandboxService:
    """Service CRUD en mémoire pour une plateforme (contrat validé, aucune persistance)."""

    real_world_operations_enabled = False

    def __init__(self, platform_code: str) -> None:
        if platform_code not in DOMAIN_MODELS:
            raise SandboxServiceError(f"Plateforme inconnue : {platform_code}")
        self.platform_code = platform_code
        self._model = DOMAIN_MODELS[platform_code]
        self._items: dict[str, ServiceItem] = {}
        self._lock = RLock()

    def create(self, payload: dict[str, Any], *, item_id: str | None = None) -> ServiceItem:
        try:
            normalized = self._model.model_validate(payload).model_dump(mode="json")
        except ValidationError as exc:
            raise InvalidServicePayload(self.platform_code, exc.errors()) from exc
        identifier = (item_id or str(uuid4())).strip()
        if not identifier:
            raise SandboxServiceError("item_id vide")
        with self._lock:
            if identifier in self._items:
                raise DuplicateServiceItem(identifier)
            item = ServiceItem(
                item_id=identifier,
                platform_code=self.platform_code,
                component=self._model.__name__,
                payload=normalized,
                created_at=datetime.now(timezone.utc),
            )
            self._items[identifier] = item
            return item

    def get(self, item_id: str) -> ServiceItem:
        with self._lock:
            try:
                return self._items[item_id]
            except KeyError as exc:
                raise UnknownServiceItem(item_id) from exc

    def list(self) -> list[ServiceItem]:
        with self._lock:
            return sorted(self._items.values(), key=lambda it: it.item_id)

    def delete(self, item_id: str) -> None:
        with self._lock:
            if item_id not in self._items:
                raise UnknownServiceItem(item_id)
            del self._items[item_id]

    def count(self) -> int:
        with self._lock:
            return len(self._items)


def build_all_services() -> dict[str, PlatformSandboxService]:
    """Retourne un service sandbox pour chacune des 20 plateformes."""
    return {code: PlatformSandboxService(code) for code in sorted(DOMAIN_MODELS)}


def service_status() -> dict[str, dict[str, Any]]:
    """Résumé par plateforme : un composant sandbox, aucune opération réelle."""
    return {
        code: {
            "platform_code": code,
            "component": DOMAIN_MODELS[code].__name__,
            "real_world_operations_enabled": False,
            "persistence": "memory",
            "status": "sandbox",
        }
        for code in sorted(DOMAIN_MODELS)
    }
