"""Volatile process memory. PostgreSQL remains the durable source of truth."""
from collections import deque
from typing import Any

class WorkingMemory:
    def __init__(self, capacity: int = 500) -> None:
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self._items = deque(maxlen=capacity)

    def remember(self, item: dict[str, Any]) -> None:
        self._items.append(dict(item))

    def recent(self, limit: int = 50) -> list[dict[str, Any]]:
        if limit < 0:
            raise ValueError("limit cannot be negative")
        return list(self._items)[-limit:] if limit else []
