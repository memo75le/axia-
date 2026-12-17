"""In-memory marketplace listing and offer rules for MP16."""
from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime, timedelta, timezone
import re
from threading import RLock
from uuid import uuid4


class MarketplaceError(ValueError):
    """Base class for invalid marketplace operations."""


class UnknownListing(MarketplaceError):
    """Raised when a listing identifier is not registered."""


class UnknownOffer(MarketplaceError):
    """Raised when an offer identifier is not registered."""


class MarketplaceConflict(MarketplaceError):
    """Raised when a listing or offer cannot transition to the requested state."""


@dataclass(frozen=True)
class Listing:
    listing_id: str
    seller_id: str
    title: str
    description: str
    price_units: int
    currency: str
    duration_days: int
    created_at: datetime
    expires_at: datetime
    status: str = "active"


@dataclass(frozen=True)
class Offer:
    offer_id: str
    listing_id: str
    buyer_id: str
    amount_units: int
    status: str = "pending"


class Marketplace:
    """Thread-safe, process-local listing/offer store for development."""

    allowed_durations = frozenset({7, 15, 30})

    def __init__(self) -> None:
        self._listings: dict[str, Listing] = {}
        self._offers: dict[str, Offer] = {}
        self._lock = RLock()

    @staticmethod
    def _time_or_now(value: datetime | None) -> datetime:
        current_time = value or datetime.now(timezone.utc)
        if current_time.tzinfo is None or current_time.utcoffset() is None:
            raise MarketplaceError("time values must be timezone-aware")
        return current_time.astimezone(timezone.utc)

    def create_listing(
        self,
        *,
        seller_id: str,
        title: str,
        description: str,
        price_units: int,
        currency: str,
        duration_days: int,
        now: datetime | None = None,
    ) -> Listing:
        seller_id = seller_id.strip()
        title = title.strip()
        description = description.strip()
        if not seller_id:
            raise MarketplaceError("seller_id is required")
        if not title or len(title) > 160:
            raise MarketplaceError("title must contain 1 to 160 characters")
        if len(description) > 5_000:
            raise MarketplaceError("description must not exceed 5000 characters")
        if type(price_units) is not int or price_units < 0:
            raise MarketplaceError("price_units must be a non-negative integer")
        if not re.fullmatch(r"[A-Z]{3}", currency):
            raise MarketplaceError("currency must be a three-letter uppercase code")
        if duration_days not in self.allowed_durations:
            raise MarketplaceError("duration_days must be 7, 15 or 30")

        created_at = self._time_or_now(now)
        listing = Listing(
            listing_id=str(uuid4()),
            seller_id=seller_id,
            title=title,
            description=description,
            price_units=price_units,
            currency=currency,
            duration_days=duration_days,
            created_at=created_at,
            expires_at=created_at + timedelta(days=duration_days),
        )
        with self._lock:
            self._listings[listing.listing_id] = listing
        return listing

    def list_active(self, *, now: datetime | None = None) -> list[Listing]:
        current_time = self._time_or_now(now)
        with self._lock:
            active = [
                listing
                for listing in self._listings.values()
                if listing.status == "active" and listing.expires_at > current_time
            ]
        return sorted(active, key=lambda listing: listing.created_at, reverse=True)

    def create_offer(
        self,
        *,
        listing_id: str,
        buyer_id: str,
        amount_units: int,
        now: datetime | None = None,
    ) -> Offer:
        buyer_id = buyer_id.strip()
        if not buyer_id:
            raise MarketplaceError("buyer_id is required")
        if type(amount_units) is not int or amount_units <= 0:
            raise MarketplaceError("amount_units must be a positive integer")
        current_time = self._time_or_now(now)
        with self._lock:
            listing = self._get_listing(listing_id)
            if listing.status != "active" or listing.expires_at <= current_time:
                raise MarketplaceConflict("listing is not active")
            if listing.seller_id == buyer_id:
                raise MarketplaceError("seller cannot make an offer on their own listing")
            offer = Offer(
                offer_id=str(uuid4()),
                listing_id=listing_id,
                buyer_id=buyer_id,
                amount_units=amount_units,
            )
            self._offers[offer.offer_id] = offer
            return offer

    def decide_offer(
        self,
        *,
        listing_id: str,
        offer_id: str,
        seller_id: str,
        accept: bool,
        now: datetime | None = None,
    ) -> Offer:
        current_time = self._time_or_now(now)
        seller_id = seller_id.strip()
        with self._lock:
            listing = self._get_listing(listing_id)
            if listing.seller_id != seller_id:
                raise MarketplaceConflict("only the seller can decide an offer")
            if listing.status != "active" or listing.expires_at <= current_time:
                raise MarketplaceConflict("listing is not active")
            offer = self._offers.get(offer_id)
            if offer is None or offer.listing_id != listing_id:
                raise UnknownOffer(offer_id)
            if offer.status != "pending":
                raise MarketplaceConflict("offer has already been decided")
            if accept and any(
                existing.listing_id == listing_id and existing.status == "accepted"
                for existing in self._offers.values()
            ):
                raise MarketplaceConflict("listing already has an accepted offer")
            decided = replace(offer, status="accepted" if accept else "rejected")
            self._offers[offer_id] = decided
            if accept:
                self._listings[listing_id] = replace(listing, status="reserved")
            return decided

    def _get_listing(self, listing_id: str) -> Listing:
        try:
            return self._listings[listing_id]
        except KeyError as exc:
            raise UnknownListing(listing_id) from exc
