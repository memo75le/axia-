from datetime import datetime, timedelta, timezone

import pytest

from app.platforms.mp14.delivery import (
    DeliveryError,
    DeliveryTracker,
    InvalidDeliveryTransition,
)


def test_delivery_requires_valid_forward_state_transitions():
    tracker = DeliveryTracker()
    now = datetime(2026, 12, 17, tzinfo=timezone.utc)
    delivery = tracker.create(
        sender_id="sender-1",
        recipient_id="recipient-1",
        actor_id="sender-1",
        now=now,
    )

    accepted = tracker.transition(
        delivery_id=delivery.delivery_id,
        status="accepted",
        actor_id="courier-1",
        now=now + timedelta(minutes=1),
    )
    picked_up = tracker.transition(
        delivery_id=delivery.delivery_id,
        status="picked_up",
        actor_id="courier-1",
        now=now + timedelta(minutes=2),
    )
    in_transit = tracker.transition(
        delivery_id=delivery.delivery_id,
        status="in_transit",
        actor_id="courier-1",
        now=now + timedelta(minutes=3),
    )
    delivered = tracker.transition(
        delivery_id=delivery.delivery_id,
        status="delivered",
        actor_id="recipient-1",
        now=now + timedelta(minutes=4),
    )

    assert accepted.status == "accepted"
    assert picked_up.status == "picked_up"
    assert in_transit.status == "in_transit"
    assert delivered.status == "delivered"
    assert len(delivered.events) == 5


def test_delivery_cannot_skip_pickup_or_move_after_delivery():
    tracker = DeliveryTracker()
    delivery = tracker.create(
        sender_id="sender-1",
        recipient_id="recipient-1",
        actor_id="sender-1",
    )

    with pytest.raises(InvalidDeliveryTransition):
        tracker.transition(
            delivery_id=delivery.delivery_id,
            status="delivered",
            actor_id="courier-1",
        )

    accepted = tracker.transition(
        delivery_id=delivery.delivery_id,
        status="accepted",
        actor_id="courier-1",
    )
    picked_up = tracker.transition(
        delivery_id=delivery.delivery_id,
        status="picked_up",
        actor_id="courier-1",
    )
    in_transit = tracker.transition(
        delivery_id=delivery.delivery_id,
        status="in_transit",
        actor_id="courier-1",
    )
    delivered = tracker.transition(
        delivery_id=delivery.delivery_id,
        status="delivered",
        actor_id="recipient-1",
    )
    with pytest.raises(InvalidDeliveryTransition):
        tracker.transition(
            delivery_id=delivered.delivery_id,
            status="in_transit",
            actor_id="courier-1",
        )
    assert accepted.status == "accepted"
    assert picked_up.status == "picked_up"
    assert in_transit.status == "in_transit"


def test_delivery_event_timestamps_cannot_move_backwards():
    tracker = DeliveryTracker()
    now = datetime(2026, 12, 17, tzinfo=timezone.utc)
    delivery = tracker.create(
        sender_id="sender-1",
        recipient_id="recipient-1",
        actor_id="sender-1",
        now=now,
    )

    with pytest.raises(DeliveryError, match="move backwards"):
        tracker.transition(
            delivery_id=delivery.delivery_id,
            status="accepted",
            actor_id="courier-1",
            now=now - timedelta(seconds=1),
        )


def test_delivery_cancellation_is_only_available_before_pickup():
    tracker = DeliveryTracker()
    delivery = tracker.create(
        sender_id="sender-1",
        recipient_id="recipient-1",
        actor_id="sender-1",
    )
    cancelled = tracker.transition(
        delivery_id=delivery.delivery_id,
        status="cancelled",
        actor_id="sender-1",
    )
    assert cancelled.status == "cancelled"

    with pytest.raises(InvalidDeliveryTransition):
        tracker.transition(
            delivery_id=cancelled.delivery_id,
            status="accepted",
            actor_id="courier-1",
        )


def test_delivery_rejects_duplicate_parties_and_blank_actor():
    tracker = DeliveryTracker()
    with pytest.raises(DeliveryError, match="must differ"):
        tracker.create(
            sender_id="same-user",
            recipient_id="same-user",
            actor_id="same-user",
        )

    delivery = tracker.create(
        sender_id="sender-1",
        recipient_id="recipient-1",
        actor_id="sender-1",
    )
    with pytest.raises(DeliveryError, match="actor_id is required"):
        tracker.transition(
            delivery_id=delivery.delivery_id,
            status="accepted",
            actor_id=" ",
        )
