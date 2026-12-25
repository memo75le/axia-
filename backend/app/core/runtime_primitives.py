"""Deterministic, process-local KIMIA runtime primitives.

These primitives do not spawn OS processes, run arbitrary code, persist state,
or provide distributed execution. They are explicit building blocks for the
next AXIA runtime increment.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, field
from enum import StrEnum
import heapq
import json
from threading import RLock
from time import monotonic
from typing import Any, Callable


class RuntimePrimitiveError(ValueError):
    """Base error for local runtime primitives."""


class QueueFull(RuntimePrimitiveError):
    pass


class DuplicateTask(RuntimePrimitiveError):
    pass


@dataclass(frozen=True)
class ScheduledTask:
    task_id: str
    payload: dict[str, Any]
    priority: int
    sequence: int


@dataclass(order=True)
class _QueueEntry:
    priority: int
    sequence: int
    task_id: str = field(compare=False)
    payload: dict[str, Any] = field(compare=False)


class TaskScheduler:
    """Bounded priority queue; lower priority number runs first, FIFO on ties."""

    def __init__(self, capacity: int = 500) -> None:
        if type(capacity) is not int or capacity < 1:
            raise RuntimePrimitiveError("capacity must be a positive integer")
        self.capacity = capacity
        self._heap: list[_QueueEntry] = []
        self._queued: set[str] = set()
        self._cancelled: set[str] = set()
        self._sequence = 0
        self._lock = RLock()

    def submit(self, task_id: str, payload: dict[str, Any], priority: int = 100) -> ScheduledTask:
        if not isinstance(task_id, str) or not task_id.strip():
            raise RuntimePrimitiveError("task_id is required")
        if type(priority) is not int or not isinstance(payload, dict):
            raise RuntimePrimitiveError("priority must be an integer and payload a dictionary")
        with self._lock:
            self._compact()
            if task_id in self._queued:
                raise DuplicateTask(task_id)
            if len(self._queued) >= self.capacity:
                raise QueueFull("task queue capacity reached")
            self._sequence += 1
            safe = deepcopy(payload)
            heapq.heappush(self._heap, _QueueEntry(priority, self._sequence, task_id, safe))
            self._queued.add(task_id)
            return ScheduledTask(task_id, deepcopy(safe), priority, self._sequence)

    def next_task(self) -> ScheduledTask | None:
        with self._lock:
            while self._heap:
                item = heapq.heappop(self._heap)
                if item.task_id in self._cancelled:
                    self._cancelled.discard(item.task_id)
                    continue
                self._queued.discard(item.task_id)
                return ScheduledTask(item.task_id, deepcopy(item.payload), item.priority, item.sequence)
            return None

    def cancel(self, task_id: str) -> bool:
        with self._lock:
            if task_id not in self._queued:
                return False
            self._queued.remove(task_id)
            self._cancelled.add(task_id)
            return True

    def __len__(self) -> int:
        with self._lock:
            return len(self._queued)

    def _compact(self) -> None:
        if self._cancelled and len(self._cancelled) > len(self._heap) // 2:
            self._heap = [x for x in self._heap if x.task_id not in self._cancelled]
            heapq.heapify(self._heap)
            self._cancelled.clear()


class ProcessState(StrEnum):
    CREATED = "created"
    READY = "ready"
    RUNNING = "running"
    BLOCKED = "blocked"
    TERMINATED = "terminated"
    FAILED = "failed"


@dataclass(frozen=True)
class ProcessRecord:
    process_id: str
    owner_id: str
    state: ProcessState
    metadata: dict[str, Any]


_PROCESS_TRANSITIONS = {
    ProcessState.CREATED: {ProcessState.READY, ProcessState.TERMINATED, ProcessState.FAILED},
    ProcessState.READY: {ProcessState.RUNNING, ProcessState.BLOCKED, ProcessState.TERMINATED, ProcessState.FAILED},
    ProcessState.RUNNING: {ProcessState.READY, ProcessState.BLOCKED, ProcessState.TERMINATED, ProcessState.FAILED},
    ProcessState.BLOCKED: {ProcessState.READY, ProcessState.TERMINATED, ProcessState.FAILED},
    ProcessState.TERMINATED: set(),
    ProcessState.FAILED: set(),
}


class ProcessManager:
    """Tracks logical workloads only; it never launches operating-system processes."""

    def __init__(self) -> None:
        self._items: dict[str, ProcessRecord] = {}
        self._lock = RLock()

    def create(self, process_id: str, owner_id: str, metadata: dict[str, Any] | None = None) -> ProcessRecord:
        if not isinstance(process_id, str) or not process_id.strip() or not isinstance(owner_id, str) or not owner_id.strip():
            raise RuntimePrimitiveError("process_id and owner_id are required")
        with self._lock:
            if process_id in self._items:
                raise RuntimePrimitiveError(f"process already exists: {process_id}")
            item = ProcessRecord(process_id, owner_id, ProcessState.CREATED, deepcopy(metadata or {}))
            self._items[process_id] = item
            return item

    def get(self, process_id: str) -> ProcessRecord:
        with self._lock:
            try:
                item = self._items[process_id]
            except KeyError as exc:
                raise RuntimePrimitiveError(f"unknown process: {process_id}") from exc
            return ProcessRecord(item.process_id, item.owner_id, item.state, deepcopy(item.metadata))

    def transition(self, process_id: str, target: ProcessState) -> ProcessRecord:
        with self._lock:
            current = self.get(process_id)
            if target not in _PROCESS_TRANSITIONS[current.state]:
                raise RuntimePrimitiveError(f"invalid process transition: {current.state.value} -> {target.value}")
            item = ProcessRecord(current.process_id, current.owner_id, target, deepcopy(current.metadata))
            self._items[process_id] = item
            return item


@dataclass(frozen=True)
class MessageEnvelope:
    message_id: str
    sender: str
    recipient: str
    channel: str
    payload: dict[str, Any]
    correlation_id: str | None = None


class InMemoryMessageBus:
    """FIFO local mailboxes with JSON-compatible payloads and bounded capacity."""

    def __init__(self, capacity_per_recipient: int = 100) -> None:
        if type(capacity_per_recipient) is not int or capacity_per_recipient < 1:
            raise RuntimePrimitiveError("capacity_per_recipient must be positive")
        self.capacity_per_recipient = capacity_per_recipient
        self._mailboxes: dict[str, list[MessageEnvelope]] = {}
        self._lock = RLock()

    def send(self, message: MessageEnvelope) -> None:
        for key in ("message_id", "sender", "recipient", "channel"):
            value = getattr(message, key)
            if not isinstance(value, str) or not value.strip():
                raise RuntimePrimitiveError(f"{key} is required")
        try:
            payload = json.loads(json.dumps(message.payload, allow_nan=False))
        except (TypeError, ValueError) as exc:
            raise RuntimePrimitiveError("payload must be JSON-compatible") from exc
        if not isinstance(payload, dict):
            raise RuntimePrimitiveError("payload must be a dictionary")
        with self._lock:
            mailbox = self._mailboxes.setdefault(message.recipient, [])
            if len(mailbox) >= self.capacity_per_recipient:
                raise QueueFull(f"mailbox full: {message.recipient}")
            mailbox.append(MessageEnvelope(message.message_id, message.sender, message.recipient,
                                           message.channel, payload, message.correlation_id))

    def receive(self, recipient: str) -> MessageEnvelope | None:
        with self._lock:
            mailbox = self._mailboxes.get(recipient, [])
            if not mailbox:
                return None
            item = mailbox.pop(0)
            return MessageEnvelope(item.message_id, item.sender, item.recipient, item.channel,
                                   deepcopy(item.payload), item.correlation_id)

    def pending(self, recipient: str) -> int:
        with self._lock:
            return len(self._mailboxes.get(recipient, []))


class HeartbeatWatchdog:
    """Caller-driven heartbeat monitor; no background thread or automatic restart."""

    def __init__(self, clock: Callable[[], float] = monotonic) -> None:
        self._clock = clock
        self._last_seen: dict[str, float] = {}
        self._lock = RLock()

    def heartbeat(self, component_id: str) -> None:
        if not isinstance(component_id, str) or not component_id.strip():
            raise RuntimePrimitiveError("component_id is required")
        with self._lock:
            self._last_seen[component_id] = self._clock()

    def is_alive(self, component_id: str, timeout_seconds: float) -> bool:
        if timeout_seconds <= 0:
            raise RuntimePrimitiveError("timeout_seconds must be positive")
        with self._lock:
            seen = self._last_seen.get(component_id)
            return seen is not None and self._clock() - seen <= timeout_seconds

    def stale_components(self, timeout_seconds: float) -> list[str]:
        if timeout_seconds <= 0:
            raise RuntimePrimitiveError("timeout_seconds must be positive")
        now = self._clock()
        with self._lock:
            return sorted(k for k, seen in self._last_seen.items() if now - seen > timeout_seconds)


__all__ = [
    "DuplicateTask", "HeartbeatWatchdog", "InMemoryMessageBus", "MessageEnvelope",
    "ProcessManager", "ProcessRecord", "ProcessState", "QueueFull",
    "RuntimePrimitiveError", "ScheduledTask", "TaskScheduler",
]
