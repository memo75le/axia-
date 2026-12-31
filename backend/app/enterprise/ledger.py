"""AXIA Enterprise Core — Append-Only Double-Entry Ledger Engine (XAF integer units).

Enforces sections 2.2, 2.3, 3.2, 3.3 of AXIA_DOCUMENTATION_TECHNIQUE_PLATEFORMES.md:
- All amounts are strictly positive integers in XAF (never float).
- Every journal balances: sum(debits) == sum(credits).
- Journals and ledger entries are append-only: never edited or deleted.
- Reversals post a new balanced opposite journal referencing reversed_journal_id.
- Transfer fee rule: 1%, minimum 100 XAF, maximum 5,000 XAF.
- Mandatory Idempotency-Key on every money operation (replay returns original, conflict raises 409).
- Append-only audit log recording every mutation.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from threading import RLock
from typing import Any
from uuid import uuid4


class LedgerError(ValueError):
    """Base error for double-entry ledger violations."""

    code = "LEDGER_ERROR"
    http_status = 422


class UnbalancedJournalError(LedgerError):
    code = "UNBALANCED_JOURNAL"
    http_status = 422


class AccountNotFoundError(LedgerError):
    code = "ACCOUNT_NOT_FOUND"
    http_status = 404


class InsufficientBalanceError(LedgerError):
    code = "INSUFFICIENT_FUNDS"
    http_status = 409


class IdempotencyMismatchError(LedgerError):
    code = "IDEMPOTENCY_CONFLICT"
    http_status = 409


class JournalAlreadyReversedError(LedgerError):
    code = "ALREADY_REVERSED"
    http_status = 409


def calculate_transfer_fee(amount_xaf: int) -> int:
    """Compute AXIA transfer fee: 1%, minimum 100 XAF, maximum 5,000 XAF."""
    if type(amount_xaf) is not int or amount_xaf <= 0:
        raise LedgerError("amount_xaf must be a positive integer")
    raw_fee = amount_xaf // 100
    if raw_fee < 100:
        return 100
    if raw_fee > 5000:
        return 5000
    return raw_fee


@dataclass(frozen=True)
class LedgerAccount:
    id: str
    code: str
    owner_id: str | None
    account_type: str  # wallet | escrow | fees | momo_clearing | reserve | treasury
    currency: str = "XAF"
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass(frozen=True)
class EntryLine:
    account_id: str
    debit: int = 0
    credit: int = 0

    def __post_init__(self) -> None:
        if type(self.debit) is not int or type(self.credit) is not int:
            raise LedgerError("debit and credit must be integers in XAF")
        if self.debit < 0 or self.credit < 0:
            raise LedgerError("debit and credit must be non-negative")
        if not ((self.debit > 0 and self.credit == 0) or (self.credit > 0 and self.debit == 0)):
            raise LedgerError("each entry must have strictly one of debit > 0 or credit > 0")


@dataclass(frozen=True)
class LedgerEntry:
    id: int
    journal_id: str
    account_id: str
    debit: int
    credit: int
    created_at: datetime


@dataclass(frozen=True)
class Journal:
    id: str
    reference: str
    description: str
    idempotency_key: str | None
    reversed_journal_id: str | None
    created_by: str | None
    entries: tuple[LedgerEntry, ...]
    created_at: datetime


@dataclass(frozen=True)
class AuditRecord:
    id: int
    actor: str
    action: str
    object_type: str
    object_id: str
    before: dict[str, Any] | None
    after: dict[str, Any] | None
    at: datetime


class DoubleEntryLedger:
    """Thread-safe double-entry accounting ledger (XAF integer units).

    Convention:
    - Customer wallet & liability accounts carry a credit-normal balance:
      balance = sum(credit) - sum(debit).
    - System clearing / treasury asset accounts (momo_clearing, treasury) are
      permitted to hold negative net credit balance (they represent external
      settlement assets backing customer wallets).
    - Customer wallet accounts and escrow accounts cannot go negative.
    """

    SYSTEM_UNBOUNDED_TYPES = frozenset({"momo_clearing", "treasury", "reserve"})

    def __init__(self) -> None:
        self._lock = RLock()
        self._accounts: dict[str, LedgerAccount] = {}
        self._accounts_by_code: dict[str, str] = {}
        self._journals: dict[str, Journal] = {}
        self._journals_by_idem: dict[str, tuple[str, tuple[tuple[str, int, int], ...]]] = {}
        self._reversed_targets: set[str] = set()
        self._entries: list[LedgerEntry] = []
        self._audit_log: list[AuditRecord] = []
        self._entry_seq = 0
        self._audit_seq = 0

        # Bootstrap canonical system accounts
        self.fees_account = self.create_account(
            code="SYS:FEES:XAF", owner_id=None, account_type="fees"
        )
        self.escrow_account = self.create_account(
            code="SYS:ESCROW:XAF", owner_id=None, account_type="escrow"
        )
        self.momo_clearing_account = self.create_account(
            code="SYS:MOMO_CLEARING:XAF", owner_id=None, account_type="momo_clearing"
        )
        self.treasury_account = self.create_account(
            code="SYS:TREASURY:XAF", owner_id=None, account_type="treasury"
        )

    def create_account(
        self,
        *,
        code: str,
        owner_id: str | None,
        account_type: str,
        currency: str = "XAF",
    ) -> LedgerAccount:
        with self._lock:
            if code in self._accounts_by_code:
                return self._accounts[self._accounts_by_code[code]]
            acc = LedgerAccount(
                id=str(uuid4()),
                code=code,
                owner_id=owner_id,
                account_type=account_type,
                currency=currency,
            )
            self._accounts[acc.id] = acc
            self._accounts_by_code[code] = acc.id
            self.record_audit(
                actor=owner_id or "system",
                action="ledger.account.create",
                object_type="ledger_account",
                object_id=acc.id,
                before=None,
                after={"code": code, "account_type": account_type, "currency": currency},
            )
            return acc

    def get_account(self, account_id: str) -> LedgerAccount:
        with self._lock:
            acc = self._accounts.get(account_id)
            if acc is None:
                raise AccountNotFoundError(f"Account not found: {account_id}")
            return acc

    def balance_of(self, account_id: str) -> int:
        with self._lock:
            self.get_account(account_id)
            return sum(e.credit - e.debit for e in self._entries if e.account_id == account_id)

    def trial_balance(self) -> dict[str, int]:
        """Verify global double-entry invariant across the entire ledger."""
        with self._lock:
            total_debits = sum(e.debit for e in self._entries)
            total_credits = sum(e.credit for e in self._entries)
            return {
                "total_debits": total_debits,
                "total_credits": total_credits,
                "difference": total_debits - total_credits,
                "journals_count": len(self._journals),
                "entries_count": len(self._entries),
            }

    def post_journal(
        self,
        *,
        reference: str,
        description: str,
        lines: list[EntryLine],
        idempotency_key: str | None = None,
        created_by: str | None = None,
        reversed_journal_id: str | None = None,
    ) -> Journal:
        if len(lines) < 2:
            raise UnbalancedJournalError("A journal requires at least two entry lines")
        total_debit = sum(line.debit for line in lines)
        total_credit = sum(line.credit for line in lines)
        if total_debit != total_credit or total_debit <= 0:
            raise UnbalancedJournalError(
                f"Journal unbalanced: debits={total_debit} != credits={total_credit}"
            )

        signature = tuple((line.account_id, line.debit, line.credit) for line in lines)

        with self._lock:
            if idempotency_key:
                existing = self._journals_by_idem.get(idempotency_key)
                if existing is not None:
                    existing_id, existing_sig = existing
                    if existing_sig != signature:
                        raise IdempotencyMismatchError(
                            f"Idempotency-Key '{idempotency_key}' reused with different payload"
                        )
                    return self._journals[existing_id]

            # Validate accounts & non-negative balance invariants for bounded accounts
            deltas: dict[str, int] = {}
            for line in lines:
                acc = self.get_account(line.account_id)
                deltas[acc.id] = deltas.get(acc.id, 0) + (line.credit - line.debit)

            for acc_id, delta in deltas.items():
                acc = self._accounts[acc_id]
                if acc.account_type not in self.SYSTEM_UNBOUNDED_TYPES and delta < 0:
                    current = self.balance_of(acc_id)
                    if current + delta < 0:
                        raise InsufficientBalanceError(
                            f"Insufficient balance on {acc.code}: have {current} XAF, need {-delta} XAF"
                        )

            now = datetime.now(timezone.utc)
            journal_id = str(uuid4())
            created_entries: list[LedgerEntry] = []
            for line in lines:
                self._entry_seq += 1
                entry = LedgerEntry(
                    id=self._entry_seq,
                    journal_id=journal_id,
                    account_id=line.account_id,
                    debit=line.debit,
                    credit=line.credit,
                    created_at=now,
                )
                self._entries.append(entry)
                created_entries.append(entry)

            journal = Journal(
                id=journal_id,
                reference=reference,
                description=description,
                idempotency_key=idempotency_key,
                reversed_journal_id=reversed_journal_id,
                created_by=created_by,
                entries=tuple(created_entries),
                created_at=now,
            )
            self._journals[journal_id] = journal
            if idempotency_key:
                self._journals_by_idem[idempotency_key] = (journal_id, signature)
            if reversed_journal_id:
                self._reversed_targets.add(reversed_journal_id)

            self.record_audit(
                actor=created_by or "system",
                action="ledger.journal.post",
                object_type="journal",
                object_id=journal_id,
                before=None,
                after={
                    "reference": reference,
                    "total_xaf": total_debit,
                    "lines": len(created_entries),
                    "reversed_journal_id": reversed_journal_id,
                },
            )
            return journal

    def reverse_journal(
        self,
        *,
        journal_id: str,
        reason: str,
        actor_id: str,
        idempotency_key: str,
    ) -> Journal:
        with self._lock:
            original = self._journals.get(journal_id)
            if original is None:
                raise LedgerError(f"Journal not found: {journal_id}")
            if journal_id in self._reversed_targets:
                # Allow idempotent replay on the same key
                existing = self._journals_by_idem.get(idempotency_key)
                if existing is not None:
                    return self._journals[existing[0]]
                raise JournalAlreadyReversedError(f"Journal already reversed: {journal_id}")

            inverse_lines = [
                EntryLine(account_id=e.account_id, debit=e.credit, credit=e.debit)
                for e in original.entries
            ]
            return self.post_journal(
                reference=f"REV-{original.reference}",
                description=f"Reversal ({reason})",
                lines=inverse_lines,
                idempotency_key=idempotency_key,
                created_by=actor_id,
                reversed_journal_id=original.id,
            )

    def get_journal(self, journal_id: str) -> Journal | None:
        with self._lock:
            return self._journals.get(journal_id)

    def record_audit(
        self,
        *,
        actor: str,
        action: str,
        object_type: str,
        object_id: str,
        before: dict[str, Any] | None,
        after: dict[str, Any] | None,
    ) -> AuditRecord:
        with self._lock:
            self._audit_seq += 1
            rec = AuditRecord(
                id=self._audit_seq,
                actor=actor,
                action=action,
                object_type=object_type,
                object_id=object_id,
                before=before,
                after=after,
                at=datetime.now(timezone.utc),
            )
            self._audit_log.append(rec)
            return rec

    def list_audit(self, limit: int = 50) -> list[AuditRecord]:
        with self._lock:
            safe = max(1, min(int(limit), 200))
            return list(reversed(self._audit_log[-safe:]))
