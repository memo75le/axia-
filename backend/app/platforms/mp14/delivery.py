"""In-memory delivery tracking state machine for MP14."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from threading import RLock
from uuid import uuid4


class DeliveryError(ValueError):
    """Base class for invalid delivery operations."""


class UnknownDelivery(DeliveryError):
    """Raised when a delivery identifier is not registered."""


class InvalidDeliveryTransition(DeliveryError):
    """Raised when a requested delivery status transition is not allowed."""


@dataclass(frozen=True)
class DeliveryEvent:
    status: str
    actor_id: str
    occurred_at: datetime


@dataclass(frozen=True)
class Delivery:
    delivery_id: str
    sender_id: str
    recipient_id: str
    status: str
    created_at: datetime
    events: tuple[DeliveryEvent, ...]


class DeliveryTracker:
    """Process-local parcel state machine; no live dispatch or GPS integration."""

    _transitions = {
        "created": frozenset({"accepted", "cancelled"}),
        "accepted": frozenset({"picked_up", "cancelled"}),
        "picked_up": frozenset({"in_transit"}),
        "in_transit": frozenset({"delivered"}),
        "delivered": frozenset(),
        "cancelled": frozenset(),
    }

    def __init__(self) -> None:
        self._deliveries: dict[str, Delivery] = {}
        self._lock = RLock()

    @staticmethod
    def _time_or_now(value: datetime | None) -> datetime:
        occurred_at = value or datetime.now(timezone.utc)
        if occurred_at.tzinfo is None or occurred_at.utcoffset() is None:
            raise DeliveryError("event time must be timezone-aware")
        return occurred_at.astimezone(timezone.utc)

    def create(
        self,
        *,
        sender_id: str,
        recipient_id: str,
        actor_id: str,
        now: datetime | None = None,
    ) -> Delivery:
        sender_id, recipient_id, actor_id = (
            sender_id.strip(),
            recipient_id.strip(),
            actor_id.strip(),
        )
        if not sender_id or not recipient_id or not actor_id:
            raise DeliveryError("sender_id, recipient_id and actor_id are required")
        if sender_id == recipient_id:
            raise DeliveryError("sender and recipient must differ")
        occurred_at = self._time_or_now(now)
        event = DeliveryEvent("created", actor_id, occurred_at)
        delivery = Delivery(
            delivery_id=str(uuid4()),
            sender_id=sender_id,
            recipient_id=recipient_id,
            status="created",
            created_at=occurred_at,
            events=(event,),
        )
        with self._lock:
            self._deliveries[delivery.delivery_id] = delivery
        return delivery

    def get(self, delivery_id: str) -> Delivery:
        with self._lock:
            try:
                return self._deliveries[delivery_id]
            except KeyError as exc:
                raise UnknownDelivery(delivery_id) from exc

    def transition(
        self,
        *,
        delivery_id: str,
        status: str,
        actor_id: str,
        now: datetime | None = None,
    ) -> Delivery:
        actor_id = actor_id.strip()
        if not actor_id:
            raise DeliveryError("actor_id is required")
        occurred_at = self._time_or_now(now)
        with self._lock:
            current = self.get(delivery_id)
            if status not in self._transitions.get(current.status, frozenset()):
                raise InvalidDeliveryTransition(
                    f"cannot transition delivery from {current.status} to {status}"
                )
            if occurred_at < current.events[-1].occurred_at:
                raise DeliveryError("event time cannot move backwards")
            event = DeliveryEvent(status, actor_id, occurred_at)
            updated = Delivery(
                delivery_id=current.delivery_id,
                sender_id=current.sender_id,
                recipient_id=current.recipient_id,
                status=status,
                created_at=current.created_at,
                events=(*current.events, event),
            )
            self._deliveries[delivery_id] = updated
            return updated
