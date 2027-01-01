from datetime import datetime, timedelta, timezone

import pytest

from app.platforms.mp16.marketplace import (
    Marketplace,
    MarketplaceConflict,
    MarketplaceError,
)


def test_listing_expiration_and_allowed_durations():
    marketplace = Marketplace()
    now = datetime(2026, 12, 17, tzinfo=timezone.utc)
    listing = marketplace.create_listing(
        seller_id="seller-1",
        title="Instrument",
        description="A used instrument",
        price_units=10_000,
        currency="XAF",
        duration_days=7,
        now=now,
    )

    assert listing.expires_at == now + timedelta(days=7)
    assert marketplace.list_active(now=now + timedelta(days=6))
    assert marketplace.list_active(now=listing.expires_at) == []


def test_only_listing_seller_can_accept_an_offer_and_only_one_is_accepted():
    marketplace = Marketplace()
    listing = marketplace.create_listing(
        seller_id="seller-1",
        title="Instrument",
        description="A used instrument",
        price_units=10_000,
        currency="XAF",
        duration_days=15,
    )
    first = marketplace.create_offer(
        listing_id=listing.listing_id,
        buyer_id="buyer-1",
        amount_units=9_000,
    )
    second = marketplace.create_offer(
        listing_id=listing.listing_id,
        buyer_id="buyer-2",
        amount_units=8_000,
    )

    with pytest.raises(MarketplaceConflict, match="only the seller"):
        marketplace.decide_offer(
            listing_id=listing.listing_id,
            offer_id=first.offer_id,
            seller_id="buyer-1",
            accept=True,
        )

    marketplace.decide_offer(
        listing_id=listing.listing_id,
        offer_id=first.offer_id,
        seller_id="seller-1",
        accept=True,
    )
    with pytest.raises(MarketplaceConflict, match="listing is not active"):
        marketplace.decide_offer(
            listing_id=listing.listing_id,
            offer_id=second.offer_id,
            seller_id="seller-1",
            accept=True,
        )
    assert marketplace.list_active() == []


def test_listing_rejects_unapproved_duration_and_non_integer_price():
    marketplace = Marketplace()
    with pytest.raises(MarketplaceError, match="duration_days"):
        marketplace.create_listing(
            seller_id="seller-1",
            title="Instrument",
            description="A used instrument",
            price_units=10_000,
            currency="XAF",
            duration_days=10,
        )

    with pytest.raises(MarketplaceError, match="price_units"):
        marketplace.create_listing(
            seller_id="seller-1",
            title="Instrument",
            description="A used instrument",
            price_units=10.5,
            currency="XAF",
            duration_days=7,
        )


def test_seller_cannot_accept_offer_after_listing_expiration():
    marketplace = Marketplace()
    now = datetime(2026, 12, 17, tzinfo=timezone.utc)
    listing = marketplace.create_listing(
        seller_id="seller-1",
        title="Instrument",
        description="A used instrument",
        price_units=10_000,
        currency="XAF",
        duration_days=7,
        now=now,
    )
    offer = marketplace.create_offer(
        listing_id=listing.listing_id,
        buyer_id="buyer-1",
        amount_units=9_000,
        now=now,
    )

    with pytest.raises(MarketplaceConflict, match="listing is not active"):
        marketplace.decide_offer(
            listing_id=listing.listing_id,
            offer_id=offer.offer_id,
            seller_id="seller-1",
            accept=True,
            now=listing.expires_at,
        )


def test_seller_cannot_make_offer_on_own_listing():
    marketplace = Marketplace()
    listing = marketplace.create_listing(
        seller_id="seller-1",
        title="Instrument",
        description="A used instrument",
        price_units=10_000,
        currency="XAF",
        duration_days=7,
    )

    with pytest.raises(MarketplaceError, match="seller cannot"):
        marketplace.create_offer(
            listing_id=listing.listing_id,
            buyer_id="seller-1",
            amount_units=9_000,
        )


def test_accepting_offer_only_reserves_listing_and_does_not_create_payment():
    marketplace = Marketplace()
    listing = marketplace.create_listing(
        seller_id="seller-1",
        title="Instrument",
        description="A used instrument",
        price_units=10_000,
        currency="XAF",
        duration_days=7,
    )
    offer = marketplace.create_offer(
        listing_id=listing.listing_id,
        buyer_id="buyer-1",
        amount_units=9_000,
    )

    accepted = marketplace.decide_offer(
        listing_id=listing.listing_id,
        offer_id=offer.offer_id,
        seller_id="seller-1",
        accept=True,
    )

    assert accepted.status == "accepted"
    assert marketplace.list_active() == []
