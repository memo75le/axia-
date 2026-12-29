"""AXIA Enterprise Core — Identity, OTP, Sessions, KYC & AXIA Banques services.

Implements section 3 of AXIA_DOCUMENTATION_TECHNIQUE_PLATEFORMES.md:
- 3.1 Identity: register (phone, 6-digit OTP valid 5 min / 3 tries), verify,
      login (Argon2id verified, 5 failures -> temporary lock), refresh, logout,
      KYC submission (AES-256-GCM encrypted ID number, controller review, tier limits).
- 3.2 Transfers: quote & execute (fee 1%, min 100 XAF, max 5,000 XAF, PIN verified,
      mandatory Idempotency-Key), payment requests (7-day expiry, single payment),
      history scoped to owner, disputes with balanced inverse journal entries.
- 3.3 Mobile Money (PawaPay sandbox: MTN_MOMO_COG & AIRTEL_COG, XAF):
      deposits credited only on confirmed final webhook (idempotent webhook replay),
      withdrawals reserve funds upfront & release on failure,
      daily reconciliation detecting discrepancies.
- 3.4 Virtual Cards (tokenized, immediate freeze/limits), Investments (risk disclosure
      accepted, no guaranteed return, closed projects rejected), Trading orders (idempotent).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from threading import RLock
from typing import Any
from uuid import uuid4

from .ledger import (
    DoubleEntryLedger,
    EntryLine,
    IdempotencyMismatchError,
    InsufficientBalanceError,
    LedgerError,
    calculate_transfer_fee,
)
from .security import (
    EnterpriseSecrets,
    REFRESH_TOKEN_TTL_SECONDS,
    decrypt_pii,
    encrypt_pii,
    generate_otp_code,
    generate_refresh_token,
    hash_otp,
    hash_password,
    hash_pin,
    hash_token,
    issue_access_token,
    verify_otp,
    verify_password,
    verify_pin,
)

OTP_TTL_SECONDS = 5 * 60
OTP_MAX_TRIES = 3
LOGIN_MAX_FAILURES = 5
LOGIN_LOCK_MINUTES = 15
PAYMENT_REQUEST_TTL_DAYS = 7

# Daily transfer ceilings in XAF per KYC level (level 0 = unverified)
KYC_LIMITS_XAF: dict[int, int] = {
    0: 25_000,
    1: 250_000,
    2: 2_000_000,
    3: 10_000_000,
}

SUPPORTED_MOMO_PROVIDERS = frozenset({"MTN_MOMO_COG", "AIRTEL_COG"})


class DomainError(ValueError):
    def __init__(self, code: str, message: str, http_status: int = 400) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.http_status = http_status


@dataclass
class UserRecord:
    id: str
    phone: str
    handle: str
    full_name: str
    password_hash: str
    pin_hash: str | None
    role: str = "client"
    status: str = "pending_verification"
    failed_login_attempts: int = 0
    locked_until: datetime | None = None
    kyc_level: int = 0
    wallet_account_id: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class OtpRecord:
    phone: str
    code_hash: str
    expires_at: datetime
    tries: int = 0
    consumed: bool = False


@dataclass
class SessionRecord:
    id: str
    user_id: str
    device: str
    refresh_hash: str
    expires_at: datetime
    revoked_at: datetime | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class KycCaseRecord:
    id: str
    user_id: str
    level: int
    status: str
    document_type: str
    document_number_encrypted: str
    documents: list[str]
    reviewed_by: str | None = None
    decision_reason: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    reviewed_at: datetime | None = None


@dataclass
class TransferRecord:
    id: str
    sender_id: str
    recipient_id: str
    sender_account_id: str
    recipient_account_id: str
    amount_xaf: int
    fee_xaf: int
    note: str
    status: str
    idempotency_key: str
    journal_id: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class PaymentRequestRecord:
    id: str
    requester_id: str
    payer_id: str
    amount_xaf: int
    reason: str
    status: str
    expires_at: datetime
    transfer_id: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class DisputeRecord:
    id: str
    transfer_id: str
    opened_by: str
    reason: str
    status: str
    reversal_journal_id: str | None = None
    resolved_by: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class MomoOperationRecord:
    id: str
    user_id: str
    direction: str  # deposit | withdrawal
    provider: str   # MTN_MOMO_COG | AIRTEL_COG
    phone: str
    amount_xaf: int
    external_id: str
    idempotency_key: str
    status: str     # pending | reserved | completed | failed | expired
    journal_id: str | None = None
    release_journal_id: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class VirtualCardRecord:
    id: str
    user_id: str
    partner_token: str
    last4: str
    limit_xaf: int
    status: str  # active | frozen | closed
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class InvestmentProjectRecord:
    id: str
    title: str
    min_amount_xaf: int
    status: str  # open | closed
    risk_warning: str


@dataclass
class SubscriptionRecord:
    id: str
    project_id: str
    user_id: str
    amount_xaf: int
    risks_accepted: bool
    journal_id: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class TradingOrderRecord:
    id: str
    user_id: str
    asset: str
    side: str  # buy | sell
    amount_xaf: int
    status: str
    idempotency_key: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class BankingEngine:
    """Thread-safe service implementing AXIA Identity, KYC & AXIA Banques (sandbox mode)."""

    def __init__(self, ledger: DoubleEntryLedger, secrets_cfg: EnterpriseSecrets) -> None:
        self.ledger = ledger
        self.secrets = secrets_cfg
        self._lock = RLock()
        self._users: dict[str, UserRecord] = {}
        self._users_by_phone: dict[str, str] = {}
        self._users_by_handle: dict[str, str] = {}
        self._otps: dict[str, OtpRecord] = {}
        self._sessions: dict[str, SessionRecord] = {}
        self._sessions_by_refresh: dict[str, str] = {}
        self._kyc_cases: dict[str, KycCaseRecord] = {}
        self._transfers: dict[str, TransferRecord] = {}
        self._transfers_by_idem: dict[str, str] = {}
        self._payment_requests: dict[str, PaymentRequestRecord] = {}
        self._disputes: dict[str, DisputeRecord] = {}
        self._momo_ops: dict[str, MomoOperationRecord] = {}
        self._momo_by_ext: dict[str, str] = {}
        self._momo_by_idem: dict[str, str] = {}
        self._cards: dict[str, VirtualCardRecord] = {}
        self._projects: dict[str, InvestmentProjectRecord] = {
            "PRJ-SOLAR-CG-01": InvestmentProjectRecord(
                id="PRJ-SOLAR-CG-01",
                title="A-I Kimia Solar — Mini-réseau Brazzaville (Pilote)",
                min_amount_xaf=10_000,
                status="open",
                risk_warning="Risque de perte en capital. Aucun rendement garanti.",
            ),
            "PRJ-AGRI-POOL-02": InvestmentProjectRecord(
                id="PRJ-AGRI-POOL-02",
                title="AXIA Agri-Tech — Coopérative Niari (Clôturé)",
                min_amount_xaf=25_000,
                status="closed",
                risk_warning="Risque de perte en capital. Aucun rendement garanti.",
            ),
        }
        self._subscriptions: dict[str, SubscriptionRecord] = {}
        self._orders: dict[str, TradingOrderRecord] = {}
        self._orders_by_idem: dict[str, str] = {}

    # ── 3.1 Identity ──────────────────────────────────────────────────────
    def register(
        self,
        *,
        phone: str,
        password: str,
        full_name: str = "",
        handle: str | None = None,
        pin: str | None = None,
        role: str = "client",
        now: datetime | None = None,
    ) -> tuple[UserRecord, str]:
        normalized_phone = phone.strip()
        if len(normalized_phone) < 8:
            raise DomainError("INVALID_PHONE", "Invalid phone number", 422)
        if role not in {"client", "agent", "controller", "admin", "high_authority"}:
            raise DomainError("INVALID_ROLE", "Unsupported role", 422)
        try:
            pw_hash = hash_password(password)
            pin_h = hash_pin(pin) if pin is not None else None
        except ValueError as exc:
            raise DomainError("WEAK_CREDENTIAL", str(exc), 422) from exc

        ts = now or datetime.now(timezone.utc)
        with self._lock:
            if normalized_phone in self._users_by_phone:
                raise DomainError("PHONE_ALREADY_USED", "Phone number is already registered", 409)
            norm_handle = (handle or f"@{normalized_phone.lstrip('+')}").strip().lower()
            if not norm_handle.startswith("@"):
                norm_handle = f"@{norm_handle}"
            if norm_handle in self._users_by_handle:
                raise DomainError("HANDLE_ALREADY_USED", "Handle already in use", 409)

            uid = str(uuid4())
            wallet = self.ledger.create_account(
                code=f"WALLET:{uid}:XAF", owner_id=uid, account_type="wallet", currency="XAF"
            )
            user = UserRecord(
                id=uid,
                phone=normalized_phone,
                handle=norm_handle,
                full_name=full_name.strip(),
                password_hash=pw_hash,
                pin_hash=pin_h,
                role=role,
                status="pending_verification",
                wallet_account_id=wallet.id,
                created_at=ts,
            )
            self._users[uid] = user
            self._users_by_phone[normalized_phone] = uid
            self._users_by_handle[norm_handle] = uid

            otp_code = generate_otp_code()
            self._otps[normalized_phone] = OtpRecord(
                phone=normalized_phone,
                code_hash=hash_otp(normalized_phone, otp_code, self.secrets.jwt_signing_key),
                expires_at=ts + timedelta(seconds=OTP_TTL_SECONDS),
            )
            self.ledger.record_audit(
                actor=uid,
                action="auth.register",
                object_type="user",
                object_id=uid,
                before=None,
                after={"phone": normalized_phone, "role": role, "status": user.status},
            )
            return user, otp_code

    def verify_registration(
        self, *, phone: str, code: str, now: datetime | None = None
    ) -> UserRecord:
        normalized_phone = phone.strip()
        ts = now or datetime.now(timezone.utc)
        with self._lock:
            otp = self._otps.get(normalized_phone)
            uid = self._users_by_phone.get(normalized_phone)
            if otp is None or uid is None:
                raise DomainError("OTP_NOT_FOUND", "No pending verification code", 404)
            if otp.consumed:
                raise DomainError("OTP_CONSUMED", "Verification code already used", 409)
            if ts > otp.expires_at:
                raise DomainError("OTP_EXPIRED", "Verification code expired", 422)
            if otp.tries >= OTP_MAX_TRIES:
                raise DomainError("OTP_TOO_MANY_TRIES", "Too many verification attempts", 429)

            otp.tries += 1
            if not verify_otp(normalized_phone, code, otp.code_hash, self.secrets.jwt_signing_key):
                if otp.tries >= OTP_MAX_TRIES:
                    raise DomainError("OTP_TOO_MANY_TRIES", "Too many verification attempts", 429)
                raise DomainError("OTP_INVALID", "Invalid verification code", 422)

            otp.consumed = True
            user = self._users[uid]
            user.status = "active"
            self.ledger.record_audit(
                actor=uid,
                action="auth.verify",
                object_type="user",
                object_id=uid,
                before={"status": "pending_verification"},
                after={"status": "active"},
            )
            return user

    def login(
        self, *, phone: str, password: str, device: str = "web", now: datetime | None = None
    ) -> dict[str, Any]:
        normalized_phone = phone.strip()
        ts = now or datetime.now(timezone.utc)
        with self._lock:
            uid = self._users_by_phone.get(normalized_phone)
            if uid is None:
                raise DomainError("INVALID_CREDENTIALS", "Invalid credentials", 401)
            user = self._users[uid]
            if user.status == "pending_verification":
                raise DomainError("ACCOUNT_UNVERIFIED", "Account not verified", 403)
            if user.status in {"suspended", "closed"}:
                raise DomainError("ACCOUNT_DISABLED", "Account is disabled", 403)
            if user.locked_until is not None and ts < user.locked_until:
                raise DomainError("ACCOUNT_LOCKED", "Account temporarily locked after failed attempts", 429)

            if not verify_password(password, user.password_hash):
                user.failed_login_attempts += 1
                if user.failed_login_attempts >= LOGIN_MAX_FAILURES:
                    user.locked_until = ts + timedelta(minutes=LOGIN_LOCK_MINUTES)
                    self.ledger.record_audit(
                        actor=uid,
                        action="auth.lockout",
                        object_type="user",
                        object_id=uid,
                        before=None,
                        after={"locked_until": user.locked_until.isoformat()},
                    )
                    raise DomainError("ACCOUNT_LOCKED", "Account temporarily locked after 5 failed attempts", 429)
                raise DomainError("INVALID_CREDENTIALS", "Invalid credentials", 401)

            user.failed_login_attempts = 0
            user.locked_until = None
            raw_refresh, refresh_hash = generate_refresh_token()
            session = SessionRecord(
                id=str(uuid4()),
                user_id=user.id,
                device=device.strip() or "unknown",
                refresh_hash=refresh_hash,
                expires_at=ts + timedelta(seconds=REFRESH_TOKEN_TTL_SECONDS),
                created_at=ts,
            )
            self._sessions[session.id] = session
            self._sessions_by_refresh[refresh_hash] = session.id
            access_token = issue_access_token(
                user_id=user.id,
                role=user.role,
                session_id=session.id,
                signing_key=self.secrets.jwt_signing_key,
                now=ts,
            )
            return {
                "access_token": access_token,
                "refresh_token": raw_refresh,
                "token_type": "bearer",
                "expires_in": 900,
                "session_id": session.id,
                "user": self.public_user(user),
            }

    def refresh_session(self, *, refresh_token: str, now: datetime | None = None) -> dict[str, Any]:
        ts = now or datetime.now(timezone.utc)
        hashed = hash_token(refresh_token)
        with self._lock:
            sid = self._sessions_by_refresh.get(hashed)
            if sid is None:
                raise DomainError("INVALID_REFRESH_TOKEN", "Refresh token is invalid", 401)
            session = self._sessions[sid]
            if session.revoked_at is not None:
                raise DomainError("TOKEN_REVOKED", "Refresh token has been revoked", 401)
            if ts > session.expires_at:
                raise DomainError("TOKEN_EXPIRED", "Refresh token expired", 401)
            user = self._users[session.user_id]
            if user.status != "active":
                raise DomainError("ACCOUNT_DISABLED", "Account is not active", 403)
            # Rotate refresh token
            session.revoked_at = ts
            new_raw, new_hash = generate_refresh_token()
            new_session = SessionRecord(
                id=str(uuid4()),
                user_id=user.id,
                device=session.device,
                refresh_hash=new_hash,
                expires_at=ts + timedelta(seconds=REFRESH_TOKEN_TTL_SECONDS),
                created_at=ts,
            )
            self._sessions[new_session.id] = new_session
            self._sessions_by_refresh[new_hash] = new_session.id
            access = issue_access_token(
                user_id=user.id,
                role=user.role,
                session_id=new_session.id,
                signing_key=self.secrets.jwt_signing_key,
                now=ts,
            )
            return {
                "access_token": access,
                "refresh_token": new_raw,
                "token_type": "bearer",
                "expires_in": 900,
                "session_id": new_session.id,
            }

    def logout(self, *, session_id: str, actor_id: str, now: datetime | None = None) -> None:
        ts = now or datetime.now(timezone.utc)
        with self._lock:
            session = self._sessions.get(session_id)
            if session is None or session.user_id != actor_id:
                raise DomainError("SESSION_NOT_FOUND", "Session not found", 404)
            session.revoked_at = ts

    def revoke_all_user_sessions(self, *, user_id: str, actor_id: str, now: datetime | None = None) -> int:
        ts = now or datetime.now(timezone.utc)
        revoked = 0
        with self._lock:
            for session in self._sessions.values():
                if session.user_id == user_id and session.revoked_at is None:
                    session.revoked_at = ts
                    revoked += 1
            self.ledger.record_audit(
                actor=actor_id,
                action="auth.sessions.revoke_all",
                object_type="user",
                object_id=user_id,
                before=None,
                after={"revoked_count": revoked},
            )
        return revoked

    def is_session_active(self, session_id: str) -> bool:
        with self._lock:
            session = self._sessions.get(session_id)
            return session is not None and session.revoked_at is None

    def get_user(self, user_id: str) -> UserRecord:
        with self._lock:
            user = self._users.get(user_id)
            if user is None:
                raise DomainError("USER_NOT_FOUND", "User not found", 404)
            return user

    def resolve_recipient(self, identifier: str) -> UserRecord:
        ident = identifier.strip()
        with self._lock:
            if ident.startswith("@"):
                uid = self._users_by_handle.get(ident.lower())
            else:
                uid = self._users_by_phone.get(ident) or self._users.get(ident, None)
                if isinstance(uid, UserRecord):
                    return uid
            if not uid or uid not in self._users:
                raise DomainError("RECIPIENT_NOT_FOUND", "Recipient not found", 404)
            return self._users[uid]

    def public_user(self, user: UserRecord) -> dict[str, Any]:
        return {
            "id": user.id,
            "phone": user.phone,
            "handle": user.handle,
            "full_name": user.full_name,
            "role": user.role,
            "status": user.status,
            "kyc_level": user.kyc_level,
            "daily_limit_xaf": KYC_LIMITS_XAF[user.kyc_level],
            "wallet_account_id": user.wallet_account_id,
            "balance_xaf": self.ledger.balance_of(user.wallet_account_id),
        }

    # ── KYC ───────────────────────────────────────────────────────────────
    def submit_kyc(
        self,
        *,
        user_id: str,
        level: int,
        document_type: str,
        document_number: str,
        documents: list[str],
    ) -> KycCaseRecord:
        if level not in {1, 2, 3}:
            raise DomainError("INVALID_KYC_LEVEL", "KYC level must be 1, 2, or 3", 422)
        if not documents:
            raise DomainError("MISSING_DOCUMENTS", "At least one document reference is required", 422)
        encrypted_number = encrypt_pii(document_number.strip(), self.secrets.pii_encryption_key)
        with self._lock:
            self.get_user(user_id)
            case = KycCaseRecord(
                id=str(uuid4()),
                user_id=user_id,
                level=level,
                status="submitted",
                document_type=document_type.strip(),
                document_number_encrypted=encrypted_number,
                documents=list(documents),
            )
            self._kyc_cases[case.id] = case
            self.ledger.record_audit(
                actor=user_id,
                action="kyc.submit",
                object_type="kyc_case",
                object_id=case.id,
                before=None,
                after={"level": level, "document_type": case.document_type},
            )
            return case

    def get_my_kyc(self, *, user_id: str) -> list[dict[str, Any]]:
        with self._lock:
            cases = [c for c in self._kyc_cases.values() if c.user_id == user_id]
            return [
                {
                    "id": c.id,
                    "user_id": c.user_id,
                    "level": c.level,
                    "status": c.status,
                    "document_type": c.document_type,
                    "document_number_masked": "****" + decrypt_pii(
                        c.document_number_encrypted, self.secrets.pii_encryption_key
                    )[-4:],
                    "documents": c.documents,
                    "reviewed_by": c.reviewed_by,
                    "decision_reason": c.decision_reason,
                    "created_at": c.created_at.isoformat(),
                }
                for c in cases
            ]

    def review_kyc(
        self, *, case_id: str, controller_id: str, approve: bool, reason: str = ""
    ) -> KycCaseRecord:
        with self._lock:
            controller = self.get_user(controller_id)
            if controller.role not in {"controller", "admin", "high_authority"}:
                raise DomainError("FORBIDDEN", "Only a controller or admin may decide KYC cases", 403)
            case = self._kyc_cases.get(case_id)
            if case is None:
                raise DomainError("KYC_NOT_FOUND", "KYC case not found", 404)
            if case.user_id == controller_id:
                raise DomainError("SELF_APPROVAL_FORBIDDEN", "Controller cannot approve own KYC", 403)
            before = {"status": case.status}
            case.status = "approved" if approve else "rejected"
            case.reviewed_by = controller_id
            case.decision_reason = reason
            case.reviewed_at = datetime.now(timezone.utc)
            if approve:
                target = self._users[case.user_id]
                target.kyc_level = max(target.kyc_level, case.level)
            self.ledger.record_audit(
                actor=controller_id,
                action="kyc.review",
                object_type="kyc_case",
                object_id=case.id,
                before=before,
                after={"status": case.status, "reason": reason},
            )
            return case

    # ── 3.2 Transfers, Requests & Disputes ────────────────────────────────
    def quote_transfer(self, *, amount_xaf: int) -> dict[str, int | str]:
        fee = calculate_transfer_fee(amount_xaf)
        return {
            "amount_xaf": amount_xaf,
            "fee_xaf": fee,
            "total_debit_xaf": amount_xaf + fee,
            "currency": "XAF",
        }

    def execute_transfer(
        self,
        *,
        sender_id: str,
        recipient_identifier: str,
        amount_xaf: int,
        note: str,
        pin: str | None,
        idempotency_key: str,
    ) -> TransferRecord:
        if not idempotency_key or not idempotency_key.strip():
            raise DomainError("IDEMPOTENCY_KEY_REQUIRED", "Idempotency-Key header is required", 400)
        if type(amount_xaf) is not int or amount_xaf <= 0:
            raise DomainError("INVALID_AMOUNT", "amount_xaf must be a positive integer", 422)

        with self._lock:
            existing_id = self._transfers_by_idem.get(idempotency_key)
            sender = self.get_user(sender_id)
            recipient = self.resolve_recipient(recipient_identifier)
            if existing_id is not None:
                prev = self._transfers[existing_id]
                if (
                    prev.sender_id != sender.id
                    or prev.recipient_id != recipient.id
                    or prev.amount_xaf != amount_xaf
                ):
                    raise DomainError("IDEMPOTENCY_CONFLICT", "Idempotency-Key reused with different parameters", 409)
                return prev

            if sender.id == recipient.id:
                raise DomainError("SELF_TRANSFER", "Cannot transfer to yourself", 422)
            if sender.pin_hash is not None and not verify_pin(pin or "", sender.pin_hash):
                raise DomainError("INVALID_PIN", "Invalid transaction PIN", 403)

            limit = KYC_LIMITS_XAF[sender.kyc_level]
            if amount_xaf > limit:
                raise DomainError(
                    "KYC_LIMIT_EXCEEDED",
                    f"Amount exceeds KYC level {sender.kyc_level} limit ({limit} XAF)",
                    422,
                )

            fee = calculate_transfer_fee(amount_xaf)
            total_debit = amount_xaf + fee
            try:
                journal = self.ledger.post_journal(
                    reference=f"TRF-{uuid4().hex[:12].upper()}",
                    description=note or "AXIA transfer",
                    lines=[
                        EntryLine(account_id=sender.wallet_account_id, debit=total_debit),
                        EntryLine(account_id=recipient.wallet_account_id, credit=amount_xaf),
                        EntryLine(account_id=self.ledger.fees_account.id, credit=fee),
                    ],
                    idempotency_key=f"trf:{idempotency_key}",
                    created_by=sender.id,
                )
            except InsufficientBalanceError as exc:
                raise DomainError("INSUFFICIENT_FUNDS", str(exc), 409) from exc
            except IdempotencyMismatchError as exc:
                raise DomainError("IDEMPOTENCY_CONFLICT", str(exc), 409) from exc

            rec = TransferRecord(
                id=str(uuid4()),
                sender_id=sender.id,
                recipient_id=recipient.id,
                sender_account_id=sender.wallet_account_id,
                recipient_account_id=recipient.wallet_account_id,
                amount_xaf=amount_xaf,
                fee_xaf=fee,
                note=note,
                status="completed",
                idempotency_key=idempotency_key,
                journal_id=journal.id,
            )
            self._transfers[rec.id] = rec
            self._transfers_by_idem[idempotency_key] = rec.id
            return rec

    def list_user_transfers(self, *, user_id: str, limit: int = 50) -> list[TransferRecord]:
        safe = max(1, min(int(limit), 50))
        with self._lock:
            items = [
                t for t in self._transfers.values()
                if t.sender_id == user_id or t.recipient_id == user_id
            ]
            items.sort(key=lambda t: t.created_at, reverse=True)
            return items[:safe]

    def get_user_transfer(self, *, user_id: str, transfer_id: str) -> TransferRecord:
        with self._lock:
            trf = self._transfers.get(transfer_id)
            if trf is None:
                raise DomainError("TRANSFER_NOT_FOUND", "Transfer not found", 404)
            if trf.sender_id != user_id and trf.recipient_id != user_id:
                raise DomainError("FORBIDDEN", "Cannot access another user's transfer", 403)
            return trf

    def create_payment_request(
        self,
        *,
        requester_id: str,
        payer_identifier: str,
        amount_xaf: int,
        reason: str,
        now: datetime | None = None,
    ) -> PaymentRequestRecord:
        if type(amount_xaf) is not int or amount_xaf <= 0:
            raise DomainError("INVALID_AMOUNT", "amount_xaf must be a positive integer", 422)
        ts = now or datetime.now(timezone.utc)
        with self._lock:
            requester = self.get_user(requester_id)
            payer = self.resolve_recipient(payer_identifier)
            if requester.id == payer.id:
                raise DomainError("INVALID_PAYER", "Cannot request money from yourself", 422)
            req = PaymentRequestRecord(
                id=str(uuid4()),
                requester_id=requester.id,
                payer_id=payer.id,
                amount_xaf=amount_xaf,
                reason=reason,
                status="pending",
                expires_at=ts + timedelta(days=PAYMENT_REQUEST_TTL_DAYS),
                created_at=ts,
            )
            self._payment_requests[req.id] = req
            return req

    def accept_payment_request(
        self,
        *,
        request_id: str,
        payer_id: str,
        pin: str | None,
        idempotency_key: str,
        now: datetime | None = None,
    ) -> tuple[PaymentRequestRecord, TransferRecord]:
        ts = now or datetime.now(timezone.utc)
        with self._lock:
            req = self._payment_requests.get(request_id)
            if req is None:
                raise DomainError("REQUEST_NOT_FOUND", "Payment request not found", 404)
            if req.payer_id != payer_id:
                raise DomainError("FORBIDDEN", "Only the designated payer may accept this request", 403)
            if req.status == "paid":
                raise DomainError("REQUEST_ALREADY_PAID", "Payment request already paid", 409)
            if ts > req.expires_at:
                req.status = "expired"
                raise DomainError("REQUEST_EXPIRED", "Payment request has expired", 422)

            trf = self.execute_transfer(
                sender_id=payer_id,
                recipient_identifier=req.requester_id,
                amount_xaf=req.amount_xaf,
                note=f"Payment request {req.id}: {req.reason}",
                pin=pin,
                idempotency_key=idempotency_key,
            )
            req.status = "paid"
            req.transfer_id = trf.id
            return req, trf

    def open_dispute_and_reverse(
        self,
        *,
        transfer_id: str,
        actor_id: str,
        reason: str,
        auto_reverse: bool = False,
        idempotency_key: str | None = None,
    ) -> DisputeRecord:
        with self._lock:
            trf = self.get_user_transfer(user_id=actor_id, transfer_id=transfer_id)
            dispute = DisputeRecord(
                id=str(uuid4()),
                transfer_id=trf.id,
                opened_by=actor_id,
                reason=reason,
                status="open",
            )
            if auto_reverse:
                rev = self.ledger.reverse_journal(
                    journal_id=trf.journal_id,
                    reason=reason,
                    actor_id=actor_id,
                    idempotency_key=idempotency_key or f"dispute:{dispute.id}",
                )
                dispute.reversal_journal_id = rev.id
                dispute.status = "reversed"
                dispute.resolved_by = actor_id
                trf.status = "reversed"
            self._disputes[dispute.id] = dispute
            return dispute

    # ── 3.3 Mobile Money (PawaPay Sandbox) ────────────────────────────────
    def initiate_momo_deposit(
        self,
        *,
        user_id: str,
        provider: str,
        phone: str,
        amount_xaf: int,
        idempotency_key: str,
    ) -> MomoOperationRecord:
        if provider not in SUPPORTED_MOMO_PROVIDERS:
            raise DomainError("UNSUPPORTED_PROVIDER", f"Supported providers: {sorted(SUPPORTED_MOMO_PROVIDERS)}", 422)
        if type(amount_xaf) is not int or amount_xaf <= 0:
            raise DomainError("INVALID_AMOUNT", "amount_xaf must be a positive integer", 422)
        if not idempotency_key.strip():
            raise DomainError("IDEMPOTENCY_KEY_REQUIRED", "Idempotency-Key header is required", 400)

        with self._lock:
            self.get_user(user_id)
            existing_id = self._momo_by_idem.get(idempotency_key)
            if existing_id:
                return self._momo_ops[existing_id]
            ext_id = f"PP-DEP-{uuid4().hex[:12].upper()}"
            op = MomoOperationRecord(
                id=str(uuid4()),
                user_id=user_id,
                direction="deposit",
                provider=provider,
                phone=phone.strip(),
                amount_xaf=amount_xaf,
                external_id=ext_id,
                idempotency_key=idempotency_key,
                status="pending",
            )
            self._momo_ops[op.id] = op
            self._momo_by_ext[ext_id] = op.id
            self._momo_by_idem[idempotency_key] = op.id
            return op

    def handle_pawapay_webhook(self, *, external_id: str, final_status: str) -> MomoOperationRecord:
        if final_status not in {"COMPLETED", "FAILED", "EXPIRED"}:
            raise DomainError("INVALID_WEBHOOK_STATUS", "final_status must be COMPLETED, FAILED, or EXPIRED", 422)
        with self._lock:
            op_id = self._momo_by_ext.get(external_id)
            if op_id is None:
                raise DomainError("MOMO_NOT_FOUND", "Unknown PawaPay external_id", 404)
            op = self._momo_ops[op_id]
            # Idempotent webhook handling: duplicate final callback never double-credits or double-releases
            if op.status in {"completed", "failed", "expired"}:
                return op

            user = self._users[op.user_id]
            if op.direction == "deposit":
                if final_status == "COMPLETED":
                    journal = self.ledger.post_journal(
                        reference=f"MOMO-DEP-{op.external_id}",
                        description=f"PawaPay {op.provider} deposit",
                        lines=[
                            EntryLine(account_id=self.ledger.momo_clearing_account.id, debit=op.amount_xaf),
                            EntryLine(account_id=user.wallet_account_id, credit=op.amount_xaf),
                        ],
                        idempotency_key=f"momo-dep:{op.external_id}",
                        created_by=user.id,
                    )
                    op.journal_id = journal.id
                    op.status = "completed"
                elif final_status == "FAILED":
                    op.status = "failed"
                else:
                    op.status = "expired"
            else:  # withdrawal
                if final_status == "COMPLETED":
                    # Move reserved funds from escrow to momo_clearing
                    journal = self.ledger.post_journal(
                        reference=f"MOMO-WD-SETTLE-{op.external_id}",
                        description=f"PawaPay {op.provider} withdrawal settled",
                        lines=[
                            EntryLine(account_id=self.ledger.escrow_account.id, debit=op.amount_xaf),
                            EntryLine(account_id=self.ledger.momo_clearing_account.id, credit=op.amount_xaf),
                        ],
                        idempotency_key=f"momo-wd-settle:{op.external_id}",
                        created_by=user.id,
                    )
                    op.release_journal_id = journal.id
                    op.status = "completed"
                else:
                    # Release reserved funds back to customer wallet
                    release = self.ledger.post_journal(
                        reference=f"MOMO-WD-REFUND-{op.external_id}",
                        description=f"PawaPay {op.provider} withdrawal failed — release reserve",
                        lines=[
                            EntryLine(account_id=self.ledger.escrow_account.id, debit=op.amount_xaf),
                            EntryLine(account_id=user.wallet_account_id, credit=op.amount_xaf),
                        ],
                        idempotency_key=f"momo-wd-refund:{op.external_id}",
                        created_by=user.id,
                    )
                    op.release_journal_id = release.id
                    op.status = "failed" if final_status == "FAILED" else "expired"
            return op

    def initiate_momo_withdrawal(
        self,
        *,
        user_id: str,
        provider: str,
        phone: str,
        amount_xaf: int,
        pin: str | None,
        idempotency_key: str,
    ) -> MomoOperationRecord:
        if provider not in SUPPORTED_MOMO_PROVIDERS:
            raise DomainError("UNSUPPORTED_PROVIDER", f"Supported providers: {sorted(SUPPORTED_MOMO_PROVIDERS)}", 422)
        if type(amount_xaf) is not int or amount_xaf <= 0:
            raise DomainError("INVALID_AMOUNT", "amount_xaf must be a positive integer", 422)
        if not idempotency_key.strip():
            raise DomainError("IDEMPOTENCY_KEY_REQUIRED", "Idempotency-Key header is required", 400)

        with self._lock:
            user = self.get_user(user_id)
            existing_id = self._momo_by_idem.get(idempotency_key)
            if existing_id:
                return self._momo_ops[existing_id]
            if user.pin_hash is not None and not verify_pin(pin or "", user.pin_hash):
                raise DomainError("INVALID_PIN", "Invalid transaction PIN", 403)

            ext_id = f"PP-WD-{uuid4().hex[:12].upper()}"
            try:
                reserve = self.ledger.post_journal(
                    reference=f"MOMO-WD-RES-{ext_id}",
                    description=f"Reserve funds for {provider} withdrawal",
                    lines=[
                        EntryLine(account_id=user.wallet_account_id, debit=amount_xaf),
                        EntryLine(account_id=self.ledger.escrow_account.id, credit=amount_xaf),
                    ],
                    idempotency_key=f"momo-wd-res:{idempotency_key}",
                    created_by=user.id,
                )
            except InsufficientBalanceError as exc:
                raise DomainError("INSUFFICIENT_FUNDS", str(exc), 409) from exc

            op = MomoOperationRecord(
                id=str(uuid4()),
                user_id=user.id,
                direction="withdrawal",
                provider=provider,
                phone=phone.strip(),
                amount_xaf=amount_xaf,
                external_id=ext_id,
                idempotency_key=idempotency_key,
                status="reserved",
                journal_id=reserve.id,
            )
            self._momo_ops[op.id] = op
            self._momo_by_ext[ext_id] = op.id
            self._momo_by_idem[idempotency_key] = op.id
            return op

    def reconcile_momo(self, *, provider_statement: list[dict[str, Any]]) -> dict[str, Any]:
        """Compare internal completed MoMo ops against external PawaPay statement lines."""
        with self._lock:
            internal = {
                op.external_id: op.amount_xaf
                for op in self._momo_ops.values()
                if op.status == "completed"
            }
            external = {
                str(row["external_id"]): int(row["amount_xaf"])
                for row in provider_statement
            }
            discrepancies: list[dict[str, Any]] = []
            for ext_id in sorted(set(internal) | set(external)):
                in_amt = internal.get(ext_id)
                ex_amt = external.get(ext_id)
                if in_amt != ex_amt:
                    discrepancies.append(
                        {
                            "external_id": ext_id,
                            "internal_amount_xaf": in_amt,
                            "provider_amount_xaf": ex_amt,
                            "status": "mismatch",
                        }
                    )
            return {
                "checked_internal": len(internal),
                "checked_provider": len(external),
                "discrepancies": discrepancies,
                "balanced": len(discrepancies) == 0,
            }

    # ── 3.4 Virtual Cards, Investments & Trading ──────────────────────────
    def issue_virtual_card(self, *, user_id: str, limit_xaf: int) -> VirtualCardRecord:
        if type(limit_xaf) is not int or limit_xaf <= 0:
            raise DomainError("INVALID_LIMIT", "limit_xaf must be a positive integer", 422)
        with self._lock:
            self.get_user(user_id)
            card = VirtualCardRecord(
                id=str(uuid4()),
                user_id=user_id,
                partner_token=f"tok_sandbox_{uuid4().hex[:16]}",
                last4=f"{1000 + (len(self._cards) * 37) % 9000}",
                limit_xaf=limit_xaf,
                status="active",
            )
            self._cards[card.id] = card
            return card

    def update_virtual_card(
        self, *, card_id: str, user_id: str, limit_xaf: int | None = None, status: str | None = None
    ) -> VirtualCardRecord:
        with self._lock:
            card = self._cards.get(card_id)
            if card is None or card.user_id != user_id:
                raise DomainError("CARD_NOT_FOUND", "Virtual card not found", 404)
            if limit_xaf is not None:
                if type(limit_xaf) is not int or limit_xaf <= 0:
                    raise DomainError("INVALID_LIMIT", "limit_xaf must be a positive integer", 422)
                card.limit_xaf = limit_xaf
            if status is not None:
                if status not in {"active", "frozen", "closed"}:
                    raise DomainError("INVALID_CARD_STATUS", "Invalid card status", 422)
                card.status = status
            return card

    def list_investment_projects(self) -> list[InvestmentProjectRecord]:
        return list(self._projects.values())

    def subscribe_project(
        self,
        *,
        user_id: str,
        project_id: str,
        amount_xaf: int,
        risks_accepted: bool,
        idempotency_key: str,
    ) -> SubscriptionRecord:
        if not risks_accepted:
            raise DomainError("RISKS_NOT_ACCEPTED", "Risk disclosure must be explicitly accepted", 422)
        with self._lock:
            user = self.get_user(user_id)
            project = self._projects.get(project_id)
            if project is None:
                raise DomainError("PROJECT_NOT_FOUND", "Investment project not found", 404)
            if project.status != "open":
                raise DomainError("PROJECT_CLOSED", "Investment project is closed", 409)
            if type(amount_xaf) is not int or amount_xaf < project.min_amount_xaf:
                raise DomainError(
                    "BELOW_MINIMUM",
                    f"Minimum subscription is {project.min_amount_xaf} XAF",
                    422,
                )
            try:
                journal = self.ledger.post_journal(
                    reference=f"INV-{uuid4().hex[:10].upper()}",
                    description=f"Subscription {project.id}",
                    lines=[
                        EntryLine(account_id=user.wallet_account_id, debit=amount_xaf),
                        EntryLine(account_id=self.ledger.escrow_account.id, credit=amount_xaf),
                    ],
                    idempotency_key=f"sub:{idempotency_key}",
                    created_by=user.id,
                )
            except InsufficientBalanceError as exc:
                raise DomainError("INSUFFICIENT_FUNDS", str(exc), 409) from exc

            sub = SubscriptionRecord(
                id=str(uuid4()),
                project_id=project.id,
                user_id=user.id,
                amount_xaf=amount_xaf,
                risks_accepted=True,
                journal_id=journal.id,
            )
            self._subscriptions[sub.id] = sub
            return sub

    def place_trading_order(
        self,
        *,
        user_id: str,
        asset: str,
        side: str,
        amount_xaf: int,
        idempotency_key: str,
    ) -> TradingOrderRecord:
        if side not in {"buy", "sell"}:
            raise DomainError("INVALID_SIDE", "side must be buy or sell", 422)
        if type(amount_xaf) is not int or amount_xaf <= 0:
            raise DomainError("INVALID_AMOUNT", "amount_xaf must be a positive integer", 422)
        if not idempotency_key.strip():
            raise DomainError("IDEMPOTENCY_KEY_REQUIRED", "Idempotency-Key header is required", 400)
        with self._lock:
            self.get_user(user_id)
            existing_id = self._orders_by_idem.get(idempotency_key)
            if existing_id:
                return self._orders[existing_id]
            order = TradingOrderRecord(
                id=str(uuid4()),
                user_id=user_id,
                asset=asset.strip().upper(),
                side=side,
                amount_xaf=amount_xaf,
                status="routed_sandbox_broker",
                idempotency_key=idempotency_key,
            )
            self._orders[order.id] = order
            self._orders_by_idem[idempotency_key] = order.id
            return order

    def list_positions(self, *, user_id: str) -> list[dict[str, Any]]:
        with self._lock:
            totals: dict[str, int] = {}
            for order in self._orders.values():
                if order.user_id != user_id:
                    continue
                delta = order.amount_xaf if order.side == "buy" else -order.amount_xaf
                totals[order.asset] = totals.get(order.asset, 0) + delta
            return [{"asset": k, "net_exposure_xaf": v} for k, v in sorted(totals.items())]
