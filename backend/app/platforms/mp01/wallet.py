"""In-memory wallet ledger primitives for MP01; no payment rail is connected."""
from __future__ import annotations

from dataclasses import dataclass, replace
import re
from threading import RLock
from uuid import uuid4


class WalletDomainError(ValueError):
    """Base class for invalid wallet domain operations."""


class UnknownWallet(WalletDomainError):
    """Raised when an account identifier is not registered."""


class DuplicateWallet(WalletDomainError):
    """Raised when an account identifier is already registered."""


class InsufficientFunds(WalletDomainError):
    """Raised when a transfer would create a negative balance."""


class IdempotencyConflict(WalletDomainError):
    """Raised when a key is reused for a different transfer."""


@dataclass(frozen=True)
class WalletAccount:
    account_id: str
    owner_id: str
    currency: str
    balance_units: int = 0

    def __post_init__(self) -> None:
        if not self.account_id.strip() or not self.owner_id.strip():
            raise WalletDomainError("account_id and owner_id are required")
        if not re.fullmatch(r"[A-Z]{3}", self.currency):
            raise WalletDomainError("currency must be a three-letter uppercase code")
        if type(self.balance_units) is not int or self.balance_units < 0:
            raise WalletDomainError("balance_units must be a non-negative integer")


@dataclass(frozen=True)
class WalletTransfer:
    transfer_id: str
    source_account_id: str
    destination_account_id: str
    amount_units: int
    currency: str
    idempotency_key: str


class WalletLedger:
    """Thread-safe, process-local ledger used for domain development and tests."""

    def __init__(self) -> None:
        self._accounts: dict[str, WalletAccount] = {}
        self._transfers: dict[str, WalletTransfer] = {}
        self._lock = RLock()

    def add_account(self, account: WalletAccount) -> None:
        with self._lock:
            if account.account_id in self._accounts:
                raise DuplicateWallet(account.account_id)
            self._accounts[account.account_id] = account

    def get_account(self, account_id: str) -> WalletAccount:
        with self._lock:
            try:
                return self._accounts[account_id]
            except KeyError as exc:
                raise UnknownWallet(account_id) from exc

    def transfer(
        self,
        *,
        source_account_id: str,
        destination_account_id: str,
        amount_units: int,
        idempotency_key: str,
    ) -> WalletTransfer:
        if type(amount_units) is not int or amount_units <= 0:
            raise WalletDomainError("amount_units must be a positive integer")
        if not idempotency_key.strip():
            raise WalletDomainError("idempotency_key is required")
        if source_account_id == destination_account_id:
            raise WalletDomainError("source and destination accounts must differ")

        with self._lock:
            existing = self._transfers.get(idempotency_key)
            if existing is not None:
                requested = (
                    source_account_id,
                    destination_account_id,
                    amount_units,
                )
                previous = (
                    existing.source_account_id,
                    existing.destination_account_id,
                    existing.amount_units,
                )
                if requested != previous:
                    raise IdempotencyConflict(idempotency_key)
                return existing

            source = self.get_account(source_account_id)
            destination = self.get_account(destination_account_id)
            if source.currency != destination.currency:
                raise WalletDomainError("currency conversion is not supported")
            if source.balance_units < amount_units:
                raise InsufficientFunds(source_account_id)

            transfer = WalletTransfer(
                transfer_id=str(uuid4()),
                source_account_id=source_account_id,
                destination_account_id=destination_account_id,
                amount_units=amount_units,
                currency=source.currency,
                idempotency_key=idempotency_key,
            )
            self._accounts[source_account_id] = replace(
                source, balance_units=source.balance_units - amount_units
            )
            self._accounts[destination_account_id] = replace(
                destination, balance_units=destination.balance_units + amount_units
            )
            self._transfers[idempotency_key] = transfer
            return transfer
