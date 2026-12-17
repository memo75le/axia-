"""In-process event bus for the first single-instance runtime."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4
import asyncio

@dataclass(frozen=True)
class RuntimeEvent:
    event_id: str
    event_type: str
    source: str
    payload: dict[str, Any] = field(default_factory=dict)
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

class EventBus:
    def __init__(self) -> None:
        self._subscribers: dict[str, list] = {}

    def subscribe(self, event_type: str, handler) -> None:
        self._subscribers.setdefault(event_type, []).append(handler)

    async def publish(self, event: RuntimeEvent) -> None:
        for handler in self._subscribers.get(event.event_type, []):
            result = handler(event)
            if asyncio.iscoroutine(result):
                await result

    @staticmethod
    def create(event_type: str, source: str, payload: dict[str, Any] | None = None) -> RuntimeEvent:
        return RuntimeEvent(str(uuid4()), event_type, source, payload or {})
