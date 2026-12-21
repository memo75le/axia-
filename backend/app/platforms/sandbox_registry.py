"""Process-local sandbox registry for all canonical AXIA platforms."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime, timezone
from threading import RLock
from uuid import uuid4

from pydantic import ValidationError

from .domain_registry import preview_domain_payload


class SandboxError(ValueError):
    """Base class for sandbox registry errors."""


class UnknownSandboxItem(SandboxError):
    """Raised when an item is not registered."""


class DuplicateSandboxItem(SandboxError):
    """Raised when an item identifier already exists."""


@dataclass(frozen=True)
class SandboxItem:
    item_id: str
    platform_code: str
    component: str
    payload: dict[str, object]
    created_at: datetime


class PlatformSandboxRegistry:
    """Thread-safe, process-local CRUD for development-only platform payloads."""

    def __init__(self) -> None:
        self._items: dict[str, dict[str, SandboxItem]] = {}
        self._lock = RLock()

    def create(
        self,
        *,
        platform_code: str,
        payload: dict[str, object],
    ) -> SandboxItem:
        component, normalized = preview_domain_payload(platform_code, payload)
        item_id = str(uuid4())
        item = SandboxItem(
            item_id=item_id,
            platform_code=platform_code,
            component=component,
            payload=deepcopy(normalized),
            created_at=datetime.now(timezone.utc),
        )
        with self._lock:
            platform_items = self._items.setdefault(platform_code, {})
            platform_items[item_id] = item
        return item

    def list(self, *, platform_code: str) -> list[SandboxItem]:
        with self._lock:
            items = list(self._items.get(platform_code, {}).values())
        return sorted(items, key=lambda item: item.created_at)

    def get(self, *, platform_code: str, item_id: str) -> SandboxItem:
        with self._lock:
            try:
                return self._items[platform_code][item_id]
            except KeyError as exc:
                raise UnknownSandboxItem(item_id) from exc

    def delete(self, *, platform_code: str, item_id: str) -> None:
        with self._lock:
            try:
                del self._items[platform_code][item_id]
            except KeyError as exc:
                raise UnknownSandboxItem(item_id) from exc
