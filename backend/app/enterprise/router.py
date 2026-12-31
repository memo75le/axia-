"""AXIA Enterprise Core — FastAPI /v1 Router.

Implements the canonical /v1 API conventions from AXIA_DOCUMENTATION_TECHNIQUE_PLATEFORMES.md:
- Prefix /v1
- Standard error envelope {code, message, request_id}
- Mandatory Idempotency-Key header on all money operations
- Short-lived access tokens (15m) + revocable refresh tokens
- Strict fail-closed secret loading (no default secrets in production/runtime)
"""
from __future__ import annotations

from dataclasses import asdict
from datetime import date
import os
from typing import Any
from uuid import uuid4

from fastapi import APIRouter, Depends, Header, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import jwt
from pydantic import BaseModel, Field

from .banking import BankingEngine, DomainError, UserRecord
from .ecosystem import EcosystemEngine
from .ledger import DoubleEntryLedger, LedgerError
from .security import EnterpriseSecrets, SecurityConfigError, decode_access_token

_bearer = HTTPBearer(auto_error=False)


class EnterpriseRuntime:
    """Lazy-initialized runtime holding the ledger, banking, and ecosystem engines."""

    def __init__(self) -> None:
        self._secrets: EnterpriseSecrets | None = None
        self.ledger: DoubleEntryLedger | None = None
        self.banking: BankingEngine | None = None
        self.ecosystem: EcosystemEngine | None = None

    def ensure_ready(self) -> tuple[DoubleEntryLedger, BankingEngine, EcosystemEngine, EnterpriseSecrets]:
        if self.banking is None or self.ecosystem is None or self.ledger is None or self._secrets is None:
            secrets_cfg = EnterpriseSecrets.from_env()
            self._secrets = secrets_cfg
            self.ledger = DoubleEntryLedger()
            self.banking = BankingEngine(self.ledger, secrets_cfg)
            self.ecosystem = EcosystemEngine(self.banking)
        return self.ledger, self.banking, self.ecosystem, self._secrets

    def reset_with_secrets(self, secrets_cfg: EnterpriseSecrets) -> None:
        self._secrets = secrets_cfg
        self.ledger = DoubleEntryLedger()
        self.banking = BankingEngine(self.ledger, secrets_cfg)
        self.ecosystem = EcosystemEngine(self.banking)


enterprise_runtime = EnterpriseRuntime()


def _error_detail(code: str, message: str, request_id: str | None = None) -> dict[str, str]:
    return {
        "code": code,
        "message": message,
        "request_id": request_id or str(uuid4()),
    }


def _raise_domain(exc: DomainError | LedgerError) -> None:
    raise HTTPException(
        status_code=exc.http_status,
        detail=_error_detail(exc.code, str(exc)),
    ) from exc


def _get_engines():
    try:
        return enterprise_runtime.ensure_ready()
    except SecurityConfigError as exc:
        raise HTTPException(
            status_code=503,
            detail=_error_detail("SECRETS_NOT_CONFIGURED", str(exc)),
        ) from exc


def _require_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
) -> tuple[UserRecord, str]:
    _, banking, _, secrets_cfg = _get_engines()
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise HTTPException(
            status_code=401,
            detail=_error_detail("AUTH_REQUIRED", "Bearer access token required"),
        )
    try:
        claims = decode_access_token(credentials.credentials, secrets_cfg.jwt_signing_key)
    except jwt.PyJWTError as exc:
        raise HTTPException(
            status_code=401,
            detail=_error_detail("INVALID_TOKEN", "Access token is invalid or expired"),
        ) from exc

    session_id = claims["sid"]
    if not banking.is_session_active(session_id):
        raise HTTPException(
            status_code=401,
            detail=_error_detail("SESSION_REVOKED", "Session has been revoked"),
        )
    try:
        user = banking.get_user(claims["sub"])
    except DomainError as exc:
        _raise_domain(exc)
    return user, session_id


# ── Pydantic Schemas ───────────────────────────────────────────────────────
class RegisterInput(BaseModel):
    phone: str = Field(min_length=8, max_length=24)
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(default="", max_length=120)
    handle: str | None = Field(default=None, max_length=40)
    pin: str | None = Field(default=None, pattern=r"^[0-9]{4,6}$")
    role: str = Field(default="client")


class VerifyInput(BaseModel):
    phone: str
    code: str = Field(min_length=6, max_length=6)


class LoginInput(BaseModel):
    phone: str
    password: str
    device: str = Field(default="web", max_length=80)


class RefreshInput(BaseModel):
    refresh_token: str = Field(min_length=16)


class KycSubmitInput(BaseModel):
    level: int = Field(ge=1, le=3)
    document_type: str = Field(min_length=2, max_length=40)
    document_number: str = Field(min_length=4, max_length=64)
    documents: list[str] = Field(min_length=1)


class KycReviewInput(BaseModel):
    approve: bool
    reason: str = Field(default="", max_length=500)


class TransferQuoteInput(BaseModel):
    amount_xaf: int = Field(gt=0)


class TransferExecuteInput(BaseModel):
    recipient: str = Field(min_length=3, max_length=80)
    amount_xaf: int = Field(gt=0)
    note: str = Field(default="", max_length=300)
    pin: str | None = None


class PaymentRequestCreateInput(BaseModel):
    payer: str = Field(min_length=3, max_length=80)
    amount_xaf: int = Field(gt=0)
    reason: str = Field(default="", max_length=300)


class PaymentRequestAcceptInput(BaseModel):
    pin: str | None = None


class DisputeInput(BaseModel):
    reason: str = Field(min_length=3, max_length=500)
    auto_reverse: bool = False


class MomoInitInput(BaseModel):
    provider: str
    phone: str = Field(min_length=8, max_length=24)
    amount_xaf: int = Field(gt=0)
    pin: str | None = None


class PawapayWebhookInput(BaseModel):
    external_id: str
    status: str


class ReconcileInput(BaseModel):
    statement: list[dict[str, Any]]


class CardCreateInput(BaseModel):
    limit_xaf: int = Field(gt=0)


class CardPatchInput(BaseModel):
    limit_xaf: int | None = Field(default=None, gt=0)
    status: str | None = None


class SubscriptionInput(BaseModel):
    project_id: str
    amount_xaf: int = Field(gt=0)
    risks_accepted: bool


class TradingOrderInput(BaseModel):
    asset: str = Field(min_length=2, max_length=20)
    side: str
    amount_xaf: int = Field(gt=0)


class ShopListingCreateInput(BaseModel):
    title: str = Field(min_length=2, max_length=160)
    price_xaf: int = Field(gt=0)
    stock: int = Field(ge=0)
    city: str = Field(min_length=2, max_length=80)
    photos: list[str] = Field(default_factory=list)
    auto_publish: bool = False


class ShopListingUpdateInput(BaseModel):
    title: str | None = None
    price_xaf: int | None = Field(default=None, gt=0)
    stock: int | None = Field(default=None, ge=0)


class ShopOrderInput(BaseModel):
    listing_id: str
    quantity: int = Field(gt=0)
    delivery_address: str = Field(min_length=3, max_length=300)


class ShopDeliverInput(BaseModel):
    delivery_code: str = Field(min_length=6, max_length=6)


class OrgCreateInput(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    country: str = Field(default="CG", min_length=2, max_length=4)


class OrgMemberInput(BaseModel):
    user_id: str
    role: str = "member"


class ChannelCreateInput(BaseModel):
    org_id: str
    name: str = Field(min_length=2, max_length=80)


class ChannelMessageInput(BaseModel):
    text: str = Field(min_length=1, max_length=4000)


class EmployeeCreateInput(BaseModel):
    org_id: str
    user_id: str
    full_name: str = Field(min_length=2, max_length=120)
    job_title: str = Field(min_length=2, max_length=120)
    role: str = "member"


class AiDocInput(BaseModel):
    title: str = Field(min_length=2, max_length=160)
    content: str = Field(min_length=2, max_length=20000)
    allowed_users: list[str] | None = None


class AiMessageInput(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


class AiEvalInput(BaseModel):
    model_name: str
    model_license: str
    cases: list[dict[str, str]]


class PropertyInput(BaseModel):
    type: str
    city: str
    price_xaf: int = Field(gt=0)
    title: str


class BookingInput(BaseModel):
    property_id: str
    check_in: date
    check_out: date
    guests: int = Field(ge=1)


class LeaseInput(BaseModel):
    tenant_id: str
    property_id: str
    monthly_rent_xaf: int = Field(gt=0)
    due_day: int = Field(ge=1, le=28)


class SolarEstimateInput(BaseModel):
    city: str
    appliances: list[dict[str, Any]]


class InterventionInput(BaseModel):
    technician_id: str
    slot_iso: str
    site_name: str


class SiteProgressInput(BaseModel):
    lot: str
    budget_xaf: int = Field(gt=0)
    expense_xaf: int = Field(ge=0)
    progress_pct: int = Field(ge=0, le=100)
    approved_overrun: bool = False


class FarmSyncInput(BaseModel):
    farm_id: str
    client_version: int = Field(ge=0)
    plots: list[dict[str, Any]]


class HarvestOfferInput(BaseModel):
    product: str
    quantity_kg: int = Field(gt=0)
    price_per_kg_xaf: int = Field(gt=0)


class HarvestReserveInput(BaseModel):
    quantity_kg: int = Field(gt=0)


class LegalCaseInput(BaseModel):
    lawyer_id: str
    subject: str
    country: str = "CG"


class CourseProgressInput(BaseModel):
    course_id: str
    lesson: str
    position_sec: int = Field(ge=0)


class QuizAttemptInput(BaseModel):
    answers: dict[str, str]


class AppointmentInput(BaseModel):
    practitioner_id: str
    specialty: str
    slot_iso: str
    consent: bool


class PharmacyRequestInput(BaseModel):
    product: str
    city: str
    requires_prescription: bool = False
    prescription_ref: str | None = None


class ResearchSampleInput(BaseModel):
    study_id: str
    sample_code: str
    value: float
    unit: str


class DevRequestInput(BaseModel):
    scope: str
    deadline: str
    budget_xaf: int = Field(gt=0)


class OsLaunchInput(BaseModel):
    step: str
    reason: str


class DesignSaveInput(BaseModel):
    title: str
    layers: list[dict[str, Any]]
    expected_version: int = Field(ge=0)


class DesignExportInput(BaseModel):
    format: str = "PNG"
    width: int = Field(default=1920, gt=0)
    height: int = Field(default=1080, gt=0)


router = APIRouter(prefix="/v1", tags=["AXIA Enterprise /v1"])


# ── System & Ledger Trial Balance ─────────────────────────────────────────
@router.get("/status")
def v1_status():
    ledger, _, _, _ = _get_engines()
    return {
        "service": "axia-enterprise-core",
        "version": "1.0.0",
        "mode": os.getenv("AXIA_ENV", "development"),
        "real_payments_enabled": False,
        "trial_balance": ledger.trial_balance(),
    }


@router.get("/audit")
def v1_audit(auth: tuple[UserRecord, str] = Depends(_require_user)):
    ledger, _, _, _ = _get_engines()
    user, _ = auth
    if user.role not in {"controller", "admin", "high_authority"}:
        raise HTTPException(status_code=403, detail=_error_detail("FORBIDDEN", "Audit access denied"))
    return {
        "items": [
            {**asdict(r), "at": r.at.isoformat()}
            for r in ledger.list_audit(limit=50)
        ]
    }


# ── 3.1 Identity ──────────────────────────────────────────────────────────
@router.post("/auth/register", status_code=201)
def auth_register(payload: RegisterInput):
    _, banking, _, _ = _get_engines()
    try:
        user, otp_code = banking.register(**payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)
    response: dict[str, Any] = {
        "user_id": user.id,
        "phone": user.phone,
        "handle": user.handle,
        "status": user.status,
    }
    if os.getenv("AXIA_ENV", "development") == "development":
        response["sandbox_otp_code"] = otp_code
    return response


@router.post("/auth/verify")
def auth_verify(payload: VerifyInput):
    _, banking, _, _ = _get_engines()
    try:
        user = banking.verify_registration(phone=payload.phone, code=payload.code)
    except DomainError as exc:
        _raise_domain(exc)
    return {"user": banking.public_user(user)}


@router.post("/auth/login")
def auth_login(payload: LoginInput):
    _, banking, _, _ = _get_engines()
    try:
        return banking.login(phone=payload.phone, password=payload.password, device=payload.device)
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/auth/refresh")
def auth_refresh(payload: RefreshInput):
    _, banking, _, _ = _get_engines()
    try:
        return banking.refresh_session(refresh_token=payload.refresh_token)
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/auth/logout")
def auth_logout(auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, session_id = auth
    try:
        banking.logout(session_id=session_id, actor_id=user.id)
    except DomainError as exc:
        _raise_domain(exc)
    return {"logged_out": True}


@router.get("/auth/me")
def auth_me(auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    return {"user": banking.public_user(user)}


@router.post("/kyc", status_code=201)
def submit_kyc(payload: KycSubmitInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        case = banking.submit_kyc(user_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)
    return {"id": case.id, "level": case.level, "status": case.status}


@router.get("/kyc/me")
def get_my_kyc(auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    return {"items": banking.get_my_kyc(user_id=user.id)}


@router.post("/kyc/{case_id}/review")
def review_kyc(case_id: str, payload: KycReviewInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        case = banking.review_kyc(case_id=case_id, controller_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)
    return {"id": case.id, "status": case.status, "reviewed_by": case.reviewed_by}


# ── 3.2 Transfers, Requests & Disputes ────────────────────────────────────
@router.post("/transfers/quote")
def transfer_quote(payload: TransferQuoteInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    try:
        return banking.quote_transfer(amount_xaf=payload.amount_xaf)
    except (DomainError, LedgerError) as exc:
        _raise_domain(exc)


@router.post("/transfers", status_code=201)
def execute_transfer(
    payload: TransferExecuteInput,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
    auth: tuple[UserRecord, str] = Depends(_require_user),
):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        trf = banking.execute_transfer(
            sender_id=user.id,
            recipient_identifier=payload.recipient,
            amount_xaf=payload.amount_xaf,
            note=payload.note,
            pin=payload.pin,
            idempotency_key=idempotency_key or "",
        )
    except (DomainError, LedgerError) as exc:
        _raise_domain(exc)
    return {
        "transfer": {**asdict(trf), "created_at": trf.created_at.isoformat()},
        "sender_balance_xaf": banking.ledger.balance_of(user.wallet_account_id),
    }


@router.get("/transfers")
def list_transfers(limit: int = 50, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    items = banking.list_user_transfers(user_id=user.id, limit=limit)
    return {"items": [{**asdict(t), "created_at": t.created_at.isoformat()} for t in items]}


@router.get("/transfers/{transfer_id}")
def get_transfer(transfer_id: str, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        trf = banking.get_user_transfer(user_id=user.id, transfer_id=transfer_id)
    except DomainError as exc:
        _raise_domain(exc)
    return {**asdict(trf), "created_at": trf.created_at.isoformat()}


@router.post("/transfers/{transfer_id}/disputes", status_code=201)
def create_dispute(
    transfer_id: str,
    payload: DisputeInput,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
    auth: tuple[UserRecord, str] = Depends(_require_user),
):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        dispute = banking.open_dispute_and_reverse(
            transfer_id=transfer_id,
            actor_id=user.id,
            reason=payload.reason,
            auto_reverse=payload.auto_reverse,
            idempotency_key=idempotency_key,
        )
    except (DomainError, LedgerError) as exc:
        _raise_domain(exc)
    return {**asdict(dispute), "created_at": dispute.created_at.isoformat()}


@router.post("/requests", status_code=201)
def create_payment_request(payload: PaymentRequestCreateInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        req = banking.create_payment_request(
            requester_id=user.id,
            payer_identifier=payload.payer,
            amount_xaf=payload.amount_xaf,
            reason=payload.reason,
        )
    except DomainError as exc:
        _raise_domain(exc)
    return {**asdict(req), "expires_at": req.expires_at.isoformat(), "created_at": req.created_at.isoformat()}


@router.post("/requests/{request_id}/accept")
def accept_payment_request(
    request_id: str,
    payload: PaymentRequestAcceptInput,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
    auth: tuple[UserRecord, str] = Depends(_require_user),
):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        req, trf = banking.accept_payment_request(
            request_id=request_id,
            payer_id=user.id,
            pin=payload.pin,
            idempotency_key=idempotency_key or "",
        )
    except (DomainError, LedgerError) as exc:
        _raise_domain(exc)
    return {"request_id": req.id, "status": req.status, "transfer_id": trf.id}


# ── 3.3 Mobile Money (PawaPay Sandbox) & Reconciliation ───────────────────
@router.post("/momo/deposits", status_code=201)
def momo_deposit(
    payload: MomoInitInput,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
    auth: tuple[UserRecord, str] = Depends(_require_user),
):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        op = banking.initiate_momo_deposit(
            user_id=user.id,
            provider=payload.provider,
            phone=payload.phone,
            amount_xaf=payload.amount_xaf,
            idempotency_key=idempotency_key or "",
        )
    except DomainError as exc:
        _raise_domain(exc)
    return {**asdict(op), "created_at": op.created_at.isoformat(), "mode": "sandbox"}


@router.post("/momo/withdrawals", status_code=201)
def momo_withdrawal(
    payload: MomoInitInput,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
    auth: tuple[UserRecord, str] = Depends(_require_user),
):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        op = banking.initiate_momo_withdrawal(
            user_id=user.id,
            provider=payload.provider,
            phone=payload.phone,
            amount_xaf=payload.amount_xaf,
            pin=payload.pin,
            idempotency_key=idempotency_key or "",
        )
    except (DomainError, LedgerError) as exc:
        _raise_domain(exc)
    return {**asdict(op), "created_at": op.created_at.isoformat(), "mode": "sandbox"}


@router.post("/webhooks/pawapay")
def pawapay_webhook(payload: PawapayWebhookInput):
    _, banking, _, _ = _get_engines()
    try:
        op = banking.handle_pawapay_webhook(external_id=payload.external_id, final_status=payload.status)
    except (DomainError, LedgerError) as exc:
        _raise_domain(exc)
    return {"external_id": op.external_id, "status": op.status, "journal_id": op.journal_id}


@router.post("/admin/reconciliation")
def admin_reconciliation(payload: ReconcileInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    if user.role not in {"agent", "controller", "admin", "high_authority"}:
        raise HTTPException(status_code=403, detail=_error_detail("FORBIDDEN", "Reconciliation requires agent/controller role"))
    return banking.reconcile_momo(provider_statement=payload.statement)


# ── 3.4 Cards, Investments & Trading ──────────────────────────────────────
@router.post("/cards", status_code=201)
def create_card(payload: CardCreateInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        card = banking.issue_virtual_card(user_id=user.id, limit_xaf=payload.limit_xaf)
    except DomainError as exc:
        _raise_domain(exc)
    return {**asdict(card), "created_at": card.created_at.isoformat()}


@router.patch("/cards/{card_id}")
def patch_card(card_id: str, payload: CardPatchInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        card = banking.update_virtual_card(card_id=card_id, user_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)
    return {**asdict(card), "created_at": card.created_at.isoformat()}


@router.get("/projects")
def list_projects():
    _, banking, _, _ = _get_engines()
    return {"items": [asdict(p) for p in banking.list_investment_projects()]}


@router.post("/subscriptions", status_code=201)
def create_subscription(
    payload: SubscriptionInput,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
    auth: tuple[UserRecord, str] = Depends(_require_user),
):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        sub = banking.subscribe_project(
            user_id=user.id,
            project_id=payload.project_id,
            amount_xaf=payload.amount_xaf,
            risks_accepted=payload.risks_accepted,
            idempotency_key=idempotency_key or str(uuid4()),
        )
    except (DomainError, LedgerError) as exc:
        _raise_domain(exc)
    return {**asdict(sub), "created_at": sub.created_at.isoformat()}


@router.post("/orders", status_code=201)
def create_trading_order(
    payload: TradingOrderInput,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
    auth: tuple[UserRecord, str] = Depends(_require_user),
):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    try:
        order = banking.place_trading_order(
            user_id=user.id,
            asset=payload.asset,
            side=payload.side,
            amount_xaf=payload.amount_xaf,
            idempotency_key=idempotency_key or "",
        )
    except DomainError as exc:
        _raise_domain(exc)
    return {**asdict(order), "created_at": order.created_at.isoformat()}


@router.get("/positions")
def get_positions(auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, banking, _, _ = _get_engines()
    user, _ = auth
    return {"items": banking.list_positions(user_id=user.id)}


# ── 4. AFRI-K Shop ────────────────────────────────────────────────────────
@router.post("/listings", status_code=201)
def create_shop_listing(payload: ShopListingCreateInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        listing = eco.create_listing(seller_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)
    return {**asdict(listing), "created_at": listing.created_at.isoformat()}


@router.patch("/listings/{listing_id}")
def update_shop_listing(listing_id: str, payload: ShopListingUpdateInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        listing = eco.update_listing(listing_id=listing_id, actor_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)
    return {**asdict(listing), "created_at": listing.created_at.isoformat()}


@router.post("/listings/{listing_id}/approve")
def approve_shop_listing(listing_id: str, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        listing = eco.approve_listing(listing_id=listing_id, controller_id=user.id)
    except DomainError as exc:
        _raise_domain(exc)
    return {"id": listing.id, "status": listing.status}


@router.post("/orders/shop", status_code=201)
def create_shop_order(
    payload: ShopOrderInput,
    idempotency_key: str | None = Header(default=None, alias="Idempotency-Key"),
    auth: tuple[UserRecord, str] = Depends(_require_user),
):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        order, delivery_code = eco.order_shop_item(
            buyer_id=user.id,
            listing_id=payload.listing_id,
            quantity=payload.quantity,
            delivery_address=payload.delivery_address,
            idempotency_key=idempotency_key or "",
        )
    except (DomainError, LedgerError) as exc:
        _raise_domain(exc)
    res = {**asdict(order), "created_at": order.created_at.isoformat()}
    if os.getenv("AXIA_ENV", "development") == "development":
        res["sandbox_delivery_code"] = delivery_code
    return res


@router.post("/orders/shop/{order_id}/deliver")
def deliver_shop_order(order_id: str, payload: ShopDeliverInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        order = eco.confirm_shop_delivery(order_id=order_id, delivery_code=payload.delivery_code, actor_id=user.id)
    except (DomainError, LedgerError) as exc:
        _raise_domain(exc)
    return {"order_id": order.id, "status": order.status, "release_journal_id": order.release_journal_id}


# ── 5. AXIA Entreprise ────────────────────────────────────────────────────
@router.post("/orgs", status_code=201)
def create_org(payload: OrgCreateInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    org = eco.create_org(owner_id=user.id, name=payload.name, country=payload.country)
    return {**asdict(org), "created_at": org.created_at.isoformat()}


@router.get("/orgs/{org_id}")
def get_org(org_id: str, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.get_org(org_id=org_id, actor_id=user.id)
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/orgs/{org_id}/members", status_code=201)
def add_org_member(org_id: str, payload: OrgMemberInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.add_org_member(org_id=org_id, actor_id=user.id, user_id=payload.user_id, role=payload.role)
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/channels", status_code=201)
def create_channel(payload: ChannelCreateInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        ch = eco.create_channel(org_id=payload.org_id, actor_id=user.id, name=payload.name)
    except DomainError as exc:
        _raise_domain(exc)
    return asdict(ch)


@router.post("/channels/{channel_id}/messages", status_code=201)
def post_channel_message(channel_id: str, payload: ChannelMessageInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        msg = eco.post_channel_message(channel_id=channel_id, sender_id=user.id, body=payload.text)
    except DomainError as exc:
        _raise_domain(exc)
    return {**asdict(msg), "created_at": msg.created_at.isoformat()}


@router.post("/employees", status_code=201)
def create_employee(payload: EmployeeCreateInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        emp = eco.create_employee(hr_actor_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)
    return asdict(emp)


@router.post("/employees/{employee_id}/offboard")
def offboard_employee(employee_id: str, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.offboard_employee(employee_id=employee_id, hr_actor_id=user.id)
    except DomainError as exc:
        _raise_domain(exc)


# ── 6. AXIA IA ────────────────────────────────────────────────────────────
@router.post("/ai/documents", status_code=201)
def ai_upload_doc(payload: AiDocInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    return eco.ai_upload_document(owner_id=user.id, **payload.model_dump())


@router.delete("/ai/documents/{doc_id}")
def ai_delete_doc(doc_id: str, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.ai_delete_document(doc_id=doc_id, actor_id=user.id)
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/ai/conversations/{conversation_id}/messages")
def ai_chat(conversation_id: str, payload: AiMessageInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.ai_send_message(conversation_id=conversation_id, user_id=user.id, message=payload.message)
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/ai/evals", status_code=201)
def ai_eval(payload: AiEvalInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    try:
        return eco.ai_run_eval(**payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


# ── 7. Subsidiaries, OS Pilot & Nolva ─────────────────────────────────────
@router.post("/properties", status_code=201)
def create_property(payload: PropertyInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    return eco.create_property(
        owner_id=user.id,
        property_type=payload.type,
        city=payload.city,
        price_xaf=payload.price_xaf,
        title=payload.title,
    )


@router.post("/bookings", status_code=201)
def create_booking(payload: BookingInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.create_booking(guest_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/leases", status_code=201)
def create_lease(payload: LeaseInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.create_lease(landlord_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/solar/estimates", status_code=201)
def solar_estimate(payload: SolarEstimateInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.compute_solar_estimate(user_id=user.id, city=payload.city, appliances=payload.appliances)
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/interventions", status_code=201)
def create_intervention(payload: InterventionInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    try:
        return eco.schedule_intervention(**payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/sites/{site_id}/progress")
def site_progress(site_id: str, payload: SiteProgressInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    try:
        return eco.record_site_progress(site_id=site_id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/farms", status_code=201)
def sync_farm(payload: FarmSyncInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.sync_farm(farmer_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/harvest-offers", status_code=201)
def create_harvest_offer(payload: HarvestOfferInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.create_harvest_offer(farmer_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/harvest-offers/{offer_id}/reserve")
def reserve_harvest(offer_id: str, payload: HarvestReserveInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    try:
        return eco.reserve_harvest(offer_id=offer_id, quantity_kg=payload.quantity_kg)
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/legal/cases", status_code=201)
def create_legal_case(payload: LegalCaseInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    return eco.create_legal_case(client_id=user.id, **payload.model_dump())


@router.get("/legal/cases/{case_id}")
def get_legal_case(case_id: str, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.get_legal_case(case_id=case_id, actor_id=user.id)
    except DomainError as exc:
        _raise_domain(exc)


@router.get("/courses")
def list_courses():
    _, _, eco, _ = _get_engines()
    return {"items": [{"id": c["id"], "title": c["title"], "lessons": c["lessons"]} for c in eco._courses.values()]}


@router.post("/progress")
def save_progress(payload: CourseProgressInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.save_course_progress(user_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/quizzes/{course_id}/attempts")
def submit_quiz(course_id: str, payload: QuizAttemptInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.submit_quiz_attempt(user_id=user.id, course_id=course_id, answers=payload.answers)
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/appointments", status_code=201)
def create_appointment(payload: AppointmentInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.create_appointment(patient_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.get("/appointments/{appointment_id}")
def get_appointment(appointment_id: str, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.get_appointment(appointment_id=appointment_id, actor_id=user.id)
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/pharmacy/requests", status_code=201)
def create_pharmacy_request(payload: PharmacyRequestInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.create_pharmacy_request(patient_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/research/records", status_code=201)
def record_research(payload: ResearchSampleInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.record_research_sample(researcher_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/dev/requests", status_code=201)
def create_dev_request(payload: DevRequestInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.create_dev_request(requester_id=user.id, **payload.model_dump())
    except DomainError as exc:
        _raise_domain(exc)


@router.get("/os/me/apps")
def os_my_apps(auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    return {"role": user.role, "apps": eco.os_apps_for_role(role=user.role)}


@router.post("/os/launches", status_code=201)
def os_launch(payload: OsLaunchInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.trigger_os_launch(actor_id=user.id, step=payload.step, reason=payload.reason)
    except DomainError as exc:
        _raise_domain(exc)


@router.put("/designs/{design_id}")
def save_design(design_id: str, payload: DesignSaveInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    user, _ = auth
    try:
        return eco.save_design(
            design_id=design_id,
            owner_id=user.id,
            title=payload.title,
            layers=payload.layers,
            expected_version=payload.expected_version,
        )
    except DomainError as exc:
        _raise_domain(exc)


@router.post("/designs/{design_id}/export", status_code=201)
def export_design(design_id: str, payload: DesignExportInput, auth: tuple[UserRecord, str] = Depends(_require_user)):
    _, _, eco, _ = _get_engines()
    try:
        return eco.export_design(design_id=design_id, fmt=payload.format, width=payload.width, height=payload.height)
    except DomainError as exc:
        _raise_domain(exc)
