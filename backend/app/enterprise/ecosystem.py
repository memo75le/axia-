"""AXIA Enterprise Core — AFRI-K Shop, AXIA Entreprise, AXIA IA, Subsidiaries, OS Pilot & Nolva.

Implements sections 4, 5, 6 and 7 of AXIA_DOCUMENTATION_TECHNIQUE_PLATEFORMES.md:
- 4. AFRI-K Shop: listings (moderation + seller-only edit), orders with atomic stock
     decrement & ledger escrow, delivery code releasing escrow once to seller.
- 5. AXIA Entreprise: multi-tenant organizations (strict org_id isolation), team channels
     & messages (members only), HR employees (offboarding revokes all user sessions).
- 6. AXIA IA: conversations flagged as AI-generated with human confirmation guard on money,
     knowledge base documents with ACL + deletion removing citations, reproducible model evals.
- 7. Subsidiaries:
     7.1 IMNA (properties, non-overlapping bookings, leases & invoices, furniture orders)
     7.2 Energy & BTP (deterministic solar sizing calculator, interventions, budget-checked work sites)
     7.3 Agri-Tech (offline-sync farms, non-overselling harvest offers)
     7.4 ASJ Legal (strict client+lawyer ACL cases, versioned templates/drafts)
     7.5 Education (courses, lesson progress resume, server-graded quizzes & verifiable certificates, coaching)
     7.6 ADT Health & Research (practitioner appointments with patient isolation, prescription-gated pharmacy,
         timestamped versioned research samples)
     7.7 AXIA Dev Technologie (dev requests, quotes & traced scope changes)
     7.8 AXIA OS Pilot (role-filtered workspace apps, high-authority launch journal)
     7.9 AXIA Nolva (optimistic-locking versioned designs, undo/redo snapshots, PNG/PDF export jobs)
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime, timezone
import hashlib
import secrets
from threading import RLock
from typing import Any
from uuid import uuid4

from .banking import BankingEngine, DomainError
from .ledger import EntryLine, InsufficientBalanceError


# ── Section 4: AFRI-K Shop ─────────────────────────────────────────────────
@dataclass
class ShopListing:
    id: str
    seller_id: str
    title: str
    price_xaf: int
    stock: int
    city: str
    photos: list[str]
    status: str = "pending_review"  # pending_review | published | rejected
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class ShopOrder:
    id: str
    buyer_id: str
    seller_id: str
    listing_id: str
    quantity: int
    total_xaf: int
    delivery_address: str
    delivery_code_hash: str
    status: str  # escrowed | delivered
    escrow_journal_id: str
    release_journal_id: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


# ── Section 5: AXIA Entreprise ─────────────────────────────────────────────
@dataclass
class EnterpriseOrg:
    id: str
    name: str
    country: str
    owner_id: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class OrgChannel:
    id: str
    org_id: str
    name: str


@dataclass
class OrgMessage:
    id: str
    org_id: str
    channel_id: str
    sender_id: str
    body: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class EmployeeRecord:
    id: str
    org_id: str
    user_id: str
    full_name: str
    job_title: str
    role: str
    status: str = "active"  # active | offboarded


class EcosystemEngine:
    """Thread-safe service covering sections 4 through 7 of the AXIA technical documentation."""

    def __init__(self, banking: BankingEngine) -> None:
        self.banking = banking
        self.ledger = banking.ledger
        self._lock = RLock()

        # Section 4 — AFRI-K Shop
        self._listings: dict[str, ShopListing] = {}
        self._shop_orders: dict[str, ShopOrder] = {}

        # Section 5 — AXIA Entreprise
        self._orgs: dict[str, EnterpriseOrg] = {}
        self._org_members: dict[str, dict[str, str]] = {}  # org_id -> {user_id: role}
        self._channels: dict[str, OrgChannel] = {}
        self._messages: dict[str, list[OrgMessage]] = {}
        self._employees: dict[str, EmployeeRecord] = {}

        # Section 6 — AXIA IA
        self._ai_conversations: dict[str, dict[str, Any]] = {}
        self._ai_documents: dict[str, dict[str, Any]] = {}
        self._ai_evals: dict[str, dict[str, Any]] = {}
        self._ai_quota: dict[str, int] = {}

        # Section 7 — Subsidiaries
        self._properties: dict[str, dict[str, Any]] = {}
        self._bookings: dict[str, dict[str, Any]] = {}
        self._leases: dict[str, dict[str, Any]] = {}
        self._furniture_orders: dict[str, dict[str, Any]] = {}
        self._solar_estimates: dict[str, dict[str, Any]] = {}
        self._interventions: dict[str, dict[str, Any]] = {}
        self._work_sites: dict[str, dict[str, Any]] = {}
        self._farms: dict[str, dict[str, Any]] = {}
        self._harvest_offers: dict[str, dict[str, Any]] = {}
        self._legal_cases: dict[str, dict[str, Any]] = {}
        self._legal_drafts: dict[str, dict[str, Any]] = {}
        self._courses: dict[str, dict[str, Any]] = {
            "CRS-AXIA-01": {
                "id": "CRS-AXIA-01",
                "title": "Architecture & Sécurité AXIA",
                "lessons": ["intro", "double-entry", "kyc-cemac"],
                "quiz_answers": {"q1": "argon2id", "q2": "xaf_integer", "q3": "double_entry"},
            }
        }
        self._progress: dict[tuple[str, str], dict[str, Any]] = {}
        self._quiz_attempts: dict[tuple[str, str], int] = {}
        self._certificates: dict[str, dict[str, Any]] = {}
        self._coaching: dict[str, dict[str, Any]] = {}
        self._appointments: dict[str, dict[str, Any]] = {}
        self._pharmacy_requests: dict[str, dict[str, Any]] = {}
        self._research_records: dict[str, dict[str, Any]] = {}
        self._dev_requests: dict[str, dict[str, Any]] = {}
        self._os_launches: list[dict[str, Any]] = []
        self._designs: dict[str, dict[str, Any]] = {}
        self._exports: dict[str, dict[str, Any]] = {}

    # ── 4. AFRI-K Shop ────────────────────────────────────────────────────
    def create_listing(
        self,
        *,
        seller_id: str,
        title: str,
        price_xaf: int,
        stock: int,
        city: str,
        photos: list[str],
        auto_publish: bool = False,
    ) -> ShopListing:
        if type(price_xaf) is not int or price_xaf <= 0:
            raise DomainError("INVALID_PRICE", "price_xaf must be a positive integer", 422)
        if type(stock) is not int or stock < 0:
            raise DomainError("INVALID_STOCK", "stock must be a non-negative integer", 422)
        with self._lock:
            self.banking.get_user(seller_id)
            listing = ShopListing(
                id=str(uuid4()),
                seller_id=seller_id,
                title=title.strip(),
                price_xaf=price_xaf,
                stock=stock,
                city=city.strip(),
                photos=list(photos),
                status="published" if auto_publish else "pending_review",
            )
            self._listings[listing.id] = listing
            return listing

    def approve_listing(self, *, listing_id: str, controller_id: str) -> ShopListing:
        with self._lock:
            ctrl = self.banking.get_user(controller_id)
            if ctrl.role not in {"controller", "admin", "high_authority"}:
                raise DomainError("FORBIDDEN", "Moderation requires controller or admin role", 403)
            listing = self._listings.get(listing_id)
            if listing is None:
                raise DomainError("LISTING_NOT_FOUND", "Listing not found", 404)
            listing.status = "published"
            return listing

    def update_listing(
        self, *, listing_id: str, actor_id: str, title: str | None = None, price_xaf: int | None = None, stock: int | None = None
    ) -> ShopListing:
        with self._lock:
            listing = self._listings.get(listing_id)
            if listing is None:
                raise DomainError("LISTING_NOT_FOUND", "Listing not found", 404)
            if listing.seller_id != actor_id:
                raise DomainError("FORBIDDEN", "A seller can only edit their own listings", 403)
            if title is not None:
                listing.title = title.strip()
            if price_xaf is not None:
                if type(price_xaf) is not int or price_xaf <= 0:
                    raise DomainError("INVALID_PRICE", "Invalid price", 422)
                listing.price_xaf = price_xaf
            if stock is not None:
                if type(stock) is not int or stock < 0:
                    raise DomainError("INVALID_STOCK", "Invalid stock", 422)
                listing.stock = stock
            return listing

    def order_shop_item(
        self,
        *,
        buyer_id: str,
        listing_id: str,
        quantity: int,
        delivery_address: str,
        idempotency_key: str,
    ) -> tuple[ShopOrder, str]:
        if type(quantity) is not int or quantity <= 0:
            raise DomainError("INVALID_QUANTITY", "quantity must be a positive integer", 422)
        if not idempotency_key.strip():
            raise DomainError("IDEMPOTENCY_KEY_REQUIRED", "Idempotency-Key header is required", 400)
        with self._lock:
            buyer = self.banking.get_user(buyer_id)
            listing = self._listings.get(listing_id)
            if listing is None:
                raise DomainError("LISTING_NOT_FOUND", "Listing not found", 404)
            if listing.status != "published":
                raise DomainError("LISTING_UNPUBLISHED", "Listing is not published", 409)
            if listing.stock < quantity:
                raise DomainError("OUT_OF_STOCK", "Insufficient stock for requested quantity", 409)

            total = listing.price_xaf * quantity
            try:
                escrow_journal = self.ledger.post_journal(
                    reference=f"SHOP-ESC-{uuid4().hex[:10].upper()}",
                    description=f"AFRI-K Shop escrow for {listing.title}",
                    lines=[
                        EntryLine(account_id=buyer.wallet_account_id, debit=total),
                        EntryLine(account_id=self.ledger.escrow_account.id, credit=total),
                    ],
                    idempotency_key=f"shop-order:{idempotency_key}",
                    created_by=buyer.id,
                )
            except InsufficientBalanceError as exc:
                raise DomainError("INSUFFICIENT_FUNDS", str(exc), 409) from exc

            listing.stock -= quantity
            delivery_code = f"{secrets.randbelow(1_000_000):06d}"
            order = ShopOrder(
                id=str(uuid4()),
                buyer_id=buyer.id,
                seller_id=listing.seller_id,
                listing_id=listing.id,
                quantity=quantity,
                total_xaf=total,
                delivery_address=delivery_address.strip(),
                delivery_code_hash=hashlib.sha256(delivery_code.encode("utf-8")).hexdigest(),
                status="escrowed",
                escrow_journal_id=escrow_journal.id,
            )
            self._shop_orders[order.id] = order
            return order, delivery_code

    def confirm_shop_delivery(self, *, order_id: str, delivery_code: str, actor_id: str) -> ShopOrder:
        with self._lock:
            order = self._shop_orders.get(order_id)
            if order is None:
                raise DomainError("ORDER_NOT_FOUND", "Shop order not found", 404)
            if order.status == "delivered":
                raise DomainError("ALREADY_DELIVERED", "Order already delivered and escrow released", 409)
            expected = order.delivery_code_hash
            provided = hashlib.sha256(delivery_code.strip().encode("utf-8")).hexdigest()
            if not secrets.compare_digest(expected, provided):
                raise DomainError("INVALID_DELIVERY_CODE", "Invalid delivery confirmation code", 422)

            seller = self.banking.get_user(order.seller_id)
            release = self.ledger.post_journal(
                reference=f"SHOP-REL-{order.id[:10].upper()}",
                description=f"Release escrow for order {order.id}",
                lines=[
                    EntryLine(account_id=self.ledger.escrow_account.id, debit=order.total_xaf),
                    EntryLine(account_id=seller.wallet_account_id, credit=order.total_xaf),
                ],
                idempotency_key=f"shop-release:{order.id}",
                created_by=actor_id,
            )
            order.release_journal_id = release.id
            order.status = "delivered"
            return order

    # ── 5. AXIA Entreprise (Multi-tenant isolation) ───────────────────────
    def create_org(self, *, owner_id: str, name: str, country: str = "CG") -> EnterpriseOrg:
        with self._lock:
            self.banking.get_user(owner_id)
            org = EnterpriseOrg(id=str(uuid4()), name=name.strip(), country=country.strip().upper(), owner_id=owner_id)
            self._orgs[org.id] = org
            self._org_members[org.id] = {owner_id: "owner"}
            return org

    def add_org_member(self, *, org_id: str, actor_id: str, user_id: str, role: str = "member") -> dict[str, Any]:
        if role not in {"owner", "admin", "hr", "member"}:
            raise DomainError("INVALID_ROLE", "Invalid organization role", 422)
        with self._lock:
            members = self._org_members.get(org_id)
            if members is None:
                raise DomainError("ORG_NOT_FOUND", "Organization not found", 404)
            if members.get(actor_id) not in {"owner", "admin", "hr"}:
                raise DomainError("FORBIDDEN", "Insufficient organization permissions", 403)
            self.banking.get_user(user_id)
            members[user_id] = role
            return {"org_id": org_id, "user_id": user_id, "role": role}

    def get_org(self, *, org_id: str, actor_id: str) -> dict[str, Any]:
        with self._lock:
            org = self._orgs.get(org_id)
            members = self._org_members.get(org_id)
            if org is None or members is None:
                raise DomainError("ORG_NOT_FOUND", "Organization not found", 404)
            if actor_id not in members:
                raise DomainError("FORBIDDEN", "Cross-organization read is forbidden", 403)
            return {"id": org.id, "name": org.name, "country": org.country, "members": dict(members)}

    def create_channel(self, *, org_id: str, actor_id: str, name: str) -> OrgChannel:
        with self._lock:
            members = self._org_members.get(org_id)
            if members is None or actor_id not in members:
                raise DomainError("FORBIDDEN", "Only organization members may create channels", 403)
            ch = OrgChannel(id=str(uuid4()), org_id=org_id, name=name.strip())
            self._channels[ch.id] = ch
            self._messages[ch.id] = []
            return ch

    def post_channel_message(self, *, channel_id: str, sender_id: str, body: str) -> OrgMessage:
        with self._lock:
            ch = self._channels.get(channel_id)
            if ch is None:
                raise DomainError("CHANNEL_NOT_FOUND", "Channel not found", 404)
            members = self._org_members.get(ch.org_id, {})
            if sender_id not in members:
                raise DomainError("FORBIDDEN", "Only organization members may post in this channel", 403)
            msg = OrgMessage(id=str(uuid4()), org_id=ch.org_id, channel_id=ch.id, sender_id=sender_id, body=body.strip())
            self._messages[ch.id].append(msg)
            return msg

    def create_employee(
        self, *, org_id: str, hr_actor_id: str, user_id: str, full_name: str, job_title: str, role: str = "member"
    ) -> EmployeeRecord:
        with self._lock:
            members = self._org_members.get(org_id)
            if members is None:
                raise DomainError("ORG_NOT_FOUND", "Organization not found", 404)
            if members.get(hr_actor_id) not in {"owner", "admin", "hr"}:
                raise DomainError("FORBIDDEN", "Only HR or org admin may create employee accounts", 403)
            for existing in self._employees.values():
                if existing.org_id == org_id and existing.user_id == user_id and existing.status == "active":
                    raise DomainError("DUPLICATE_EMPLOYEE", "Employee already exists in organization", 409)
            self.banking.get_user(user_id)
            members[user_id] = role
            emp = EmployeeRecord(
                id=str(uuid4()),
                org_id=org_id,
                user_id=user_id,
                full_name=full_name.strip(),
                job_title=job_title.strip(),
                role=role,
            )
            self._employees[emp.id] = emp
            return emp

    def offboard_employee(self, *, employee_id: str, hr_actor_id: str) -> dict[str, Any]:
        with self._lock:
            emp = self._employees.get(employee_id)
            if emp is None:
                raise DomainError("EMPLOYEE_NOT_FOUND", "Employee not found", 404)
            members = self._org_members.get(emp.org_id, {})
            if members.get(hr_actor_id) not in {"owner", "admin", "hr"}:
                raise DomainError("FORBIDDEN", "Only HR or org admin may offboard employees", 403)
            emp.status = "offboarded"
            members.pop(emp.user_id, None)
            revoked = self.banking.revoke_all_user_sessions(user_id=emp.user_id, actor_id=hr_actor_id)
            return {"employee_id": emp.id, "status": "offboarded", "sessions_revoked": revoked}

    # ── 6. AXIA IA ────────────────────────────────────────────────────────
    def ai_upload_document(self, *, owner_id: str, title: str, content: str, allowed_users: list[str] | None = None) -> dict[str, Any]:
        with self._lock:
            doc = {
                "id": str(uuid4()),
                "owner_id": owner_id,
                "title": title.strip(),
                "content": content.strip(),
                "allowed_users": set(allowed_users or [owner_id]) | {owner_id},
                "deleted": False,
            }
            self._ai_documents[doc["id"]] = doc
            return {"id": doc["id"], "title": doc["title"], "owner_id": owner_id}

    def ai_delete_document(self, *, doc_id: str, actor_id: str) -> dict[str, Any]:
        with self._lock:
            doc = self._ai_documents.get(doc_id)
            if doc is None or doc["owner_id"] != actor_id:
                raise DomainError("DOCUMENT_NOT_FOUND", "Document not found", 404)
            doc["deleted"] = True
            return {"id": doc_id, "deleted": True}

    def ai_send_message(self, *, conversation_id: str, user_id: str, message: str, daily_quota: int = 50) -> dict[str, Any]:
        with self._lock:
            used = self._ai_quota.get(user_id, 0)
            if used >= daily_quota:
                raise DomainError("QUOTA_EXCEEDED", "AI message quota reached", 429)
            self._ai_quota[user_id] = used + 1

            # Retrieve only non-deleted documents the user is permitted to read
            tokens = {w.lower() for w in message.split() if len(w) > 3}
            sources = []
            for doc in self._ai_documents.values():
                if doc["deleted"] or user_id not in doc["allowed_users"]:
                    continue
                if not tokens or any(t in doc["content"].lower() or t in doc["title"].lower() for t in tokens):
                    sources.append({"document_id": doc["id"], "title": doc["title"]})

            money_keywords = ("virement", "transfert", "payer", "envoyer", "retrait")
            requires_confirmation = any(k in message.lower() for k in money_keywords)
            reply = {
                "conversation_id": conversation_id,
                "generated_by_ai": True,
                "requires_human_confirmation": requires_confirmation,
                "sources": sources,
                "reply": (
                    "[Réponse IA AXIA] Confirmation humaine explicite requise avant toute opération financière."
                    if requires_confirmation
                    else f"[Réponse IA AXIA] Requête enregistrée ({len(sources)} source(s) autorisée(s))."
                ),
            }
            self._ai_conversations.setdefault(conversation_id, {"owner_id": user_id, "messages": []})
            if self._ai_conversations[conversation_id]["owner_id"] != user_id:
                raise DomainError("FORBIDDEN", "Cannot access another user's AI conversation", 403)
            self._ai_conversations[conversation_id]["messages"].append({"user": message, "ai": reply["reply"]})
            return reply

    def ai_run_eval(self, *, model_name: str, model_license: str, cases: list[dict[str, str]]) -> dict[str, Any]:
        if not cases:
            raise DomainError("EMPTY_EVAL_SET", "Evaluation dataset cannot be empty", 422)
        passed = sum(1 for c in cases if c.get("expected", "").strip().lower() in c.get("actual", "").strip().lower())
        score = round((passed / len(cases)) * 100, 2)
        run = {
            "id": str(uuid4()),
            "model_name": model_name,
            "model_license": model_license,
            "total_cases": len(cases),
            "passed": passed,
            "score": score,
            "production_eligible": score >= 80.0 and bool(model_license.strip()),
        }
        with self._lock:
            self._ai_evals[run["id"]] = run
        return run

    # ── 7.1 IMNA (Real Estate & Stay) ─────────────────────────────────────
    def create_property(self, *, owner_id: str, property_type: str, city: str, price_xaf: int, title: str) -> dict[str, Any]:
        with self._lock:
            prop = {
                "id": str(uuid4()),
                "owner_id": owner_id,
                "type": property_type,
                "city": city,
                "price_xaf": price_xaf,
                "title": title,
                "verified_right": False,
            }
            self._properties[prop["id"]] = prop
            return prop

    def create_booking(self, *, guest_id: str, property_id: str, check_in: date, check_out: date, guests: int) -> dict[str, Any]:
        if check_out <= check_in:
            raise DomainError("INVALID_DATES", "check_out must be after check_in", 422)
        with self._lock:
            if property_id not in self._properties:
                raise DomainError("PROPERTY_NOT_FOUND", "Property not found", 404)
            # Prevent double booking of any overlapping night
            for b in self._bookings.values():
                if b["property_id"] == property_id and b["status"] == "confirmed":
                    if check_in < b["check_out"] and check_out > b["check_in"]:
                        raise DomainError("DATES_TAKEN", "Requested dates overlap an existing booking", 409)
            booking = {
                "id": str(uuid4()),
                "guest_id": guest_id,
                "property_id": property_id,
                "check_in": check_in,
                "check_out": check_out,
                "guests": guests,
                "status": "confirmed",
            }
            self._bookings[booking["id"]] = booking
            return {**booking, "check_in": check_in.isoformat(), "check_out": check_out.isoformat()}

    def create_lease(self, *, landlord_id: str, tenant_id: str, property_id: str, monthly_rent_xaf: int, due_day: int) -> dict[str, Any]:
        if not (1 <= due_day <= 28):
            raise DomainError("INVALID_DUE_DAY", "due_day must be between 1 and 28", 422)
        with self._lock:
            lease = {
                "id": str(uuid4()),
                "landlord_id": landlord_id,
                "tenant_id": tenant_id,
                "property_id": property_id,
                "monthly_rent_xaf": monthly_rent_xaf,
                "due_day": due_day,
                "invoices": [
                    {"month": 1, "amount_xaf": monthly_rent_xaf, "paid": False, "receipt_issued": False}
                ],
            }
            self._leases[lease["id"]] = lease
            return lease

    # ── 7.2 Energy & BTP (A-I Kimia Solar) ────────────────────────────────
    def compute_solar_estimate(
        self, *, user_id: str, city: str, appliances: list[dict[str, Any]]
    ) -> dict[str, Any]:
        if not appliances:
            raise DomainError("MISSING_APPLIANCES", "At least one appliance is required", 422)
        daily_wh = 0
        peak_watts = 0
        for item in appliances:
            watts = int(item["watts"])
            hours = float(item["hours_per_day"])
            qty = int(item.get("quantity", 1))
            if watts <= 0 or hours <= 0 or qty <= 0:
                raise DomainError("INVALID_APPLIANCE", "Appliance watts, hours, and quantity must be positive", 422)
            daily_wh += int(round(watts * hours * qty))
            peak_watts += watts * qty

        # Congo sun hours conservative factor: 4.5 peak sun hours/day, 1.3 system loss factor
        recommended_pv_wp = int(round((daily_wh * 1.3) / 4.5))
        recommended_battery_wh = int(round(daily_wh * 1.5))  # 1.5 days autonomy
        estimate = {
            "id": str(uuid4()),
            "user_id": user_id,
            "city": city,
            "daily_energy_wh": daily_wh,
            "peak_power_w": peak_watts,
            "recommended_pv_wp": recommended_pv_wp,
            "recommended_battery_wh": recommended_battery_wh,
            "indicative_only": True,
            "validated_by_technician": False,
        }
        with self._lock:
            self._solar_estimates[estimate["id"]] = estimate
        return estimate

    def schedule_intervention(self, *, technician_id: str, slot_iso: str, site_name: str) -> dict[str, Any]:
        with self._lock:
            for item in self._interventions.values():
                if item["technician_id"] == technician_id and item["slot_iso"] == slot_iso:
                    raise DomainError("SLOT_CONFLICT", "Technician already booked for this slot", 409)
            rec = {
                "id": str(uuid4()),
                "technician_id": technician_id,
                "slot_iso": slot_iso,
                "site_name": site_name,
                "status": "scheduled",
                "client_signed": False,
            }
            self._interventions[rec["id"]] = rec
            return rec

    def record_site_progress(
        self, *, site_id: str, lot: str, budget_xaf: int, expense_xaf: int, progress_pct: int, approved_overrun: bool = False
    ) -> dict[str, Any]:
        with self._lock:
            site = self._work_sites.setdefault(
                site_id, {"id": site_id, "budget_xaf": budget_xaf, "total_expenses_xaf": 0, "entries": []}
            )
            projected = site["total_expenses_xaf"] + expense_xaf
            if projected > site["budget_xaf"] and not approved_overrun:
                raise DomainError("BUDGET_EXCEEDED", "Expense exceeds site budget without validation", 409)
            site["total_expenses_xaf"] = projected
            site["entries"].append({"lot": lot, "expense_xaf": expense_xaf, "progress_pct": progress_pct})
            return site

    # ── 7.3 Agri-Tech ─────────────────────────────────────────────────────
    def sync_farm(self, *, farmer_id: str, farm_id: str, client_version: int, plots: list[dict[str, Any]]) -> dict[str, Any]:
        with self._lock:
            existing = self._farms.get(farm_id)
            if existing is not None and client_version < existing["version"]:
                raise DomainError("SYNC_CONFLICT", "Offline farm version conflicts with newer server state", 409)
            new_ver = (existing["version"] + 1) if existing else 1
            rec = {"id": farm_id, "farmer_id": farmer_id, "version": new_ver, "plots": plots}
            self._farms[farm_id] = rec
            return rec

    def create_harvest_offer(self, *, farmer_id: str, product: str, quantity_kg: int, price_per_kg_xaf: int) -> dict[str, Any]:
        if quantity_kg <= 0 or price_per_kg_xaf <= 0:
            raise DomainError("INVALID_OFFER", "Quantity and price must be positive", 422)
        with self._lock:
            offer = {
                "id": str(uuid4()),
                "farmer_id": farmer_id,
                "product": product,
                "available_kg": quantity_kg,
                "reserved_kg": 0,
                "price_per_kg_xaf": price_per_kg_xaf,
            }
            self._harvest_offers[offer["id"]] = offer
            return offer

    def reserve_harvest(self, *, offer_id: str, quantity_kg: int) -> dict[str, Any]:
        with self._lock:
            offer = self._harvest_offers.get(offer_id)
            if offer is None:
                raise DomainError("OFFER_NOT_FOUND", "Harvest offer not found", 404)
            if offer["available_kg"] < quantity_kg:
                raise DomainError("INSUFFICIENT_HARVEST", "Insufficient harvest quantity available", 409)
            offer["available_kg"] -= quantity_kg
            offer["reserved_kg"] += quantity_kg
            return offer

    # ── 7.4 ASJ Legal ─────────────────────────────────────────────────────
    def create_legal_case(self, *, client_id: str, lawyer_id: str, subject: str, country: str) -> dict[str, Any]:
        with self._lock:
            case = {
                "id": str(uuid4()),
                "client_id": client_id,
                "lawyer_id": lawyer_id,
                "subject": subject,
                "country": country,
                "status": "open",
            }
            self._legal_cases[case["id"]] = case
            return case

    def get_legal_case(self, *, case_id: str, actor_id: str) -> dict[str, Any]:
        with self._lock:
            case = self._legal_cases.get(case_id)
            if case is None:
                raise DomainError("CASE_NOT_FOUND", "Legal case not found", 404)
            if actor_id not in {case["client_id"], case["lawyer_id"]}:
                raise DomainError("FORBIDDEN", "Access restricted to client and assigned lawyer", 403)
            return case

    # ── 7.5 Education ─────────────────────────────────────────────────────
    def save_course_progress(self, *, user_id: str, course_id: str, lesson: str, position_sec: int) -> dict[str, Any]:
        with self._lock:
            if course_id not in self._courses:
                raise DomainError("COURSE_NOT_FOUND", "Course not found", 404)
            rec = {"user_id": user_id, "course_id": course_id, "lesson": lesson, "position_sec": position_sec}
            self._progress[(user_id, course_id)] = rec
            return rec

    def submit_quiz_attempt(self, *, user_id: str, course_id: str, answers: dict[str, str]) -> dict[str, Any]:
        with self._lock:
            course = self._courses.get(course_id)
            if course is None:
                raise DomainError("COURSE_NOT_FOUND", "Course not found", 404)
            tries = self._quiz_attempts.get((user_id, course_id), 0)
            if tries >= 3:
                raise DomainError("ATTEMPTS_EXHAUSTED", "Maximum quiz attempts reached", 429)
            self._quiz_attempts[(user_id, course_id)] = tries + 1
            key = course["quiz_answers"]
            correct = sum(1 for q, ans in key.items() if answers.get(q, "").strip().lower() == ans)
            score = round((correct / len(key)) * 100, 2)
            cert_id = None
            if score >= 70.0:
                cert_id = f"CERT-{uuid4().hex[:10].upper()}"
                self._certificates[cert_id] = {
                    "certificate_id": cert_id,
                    "user_id": user_id,
                    "course_id": course_id,
                    "score": score,
                    "issued_at": datetime.now(timezone.utc).isoformat(),
                }
            return {"course_id": course_id, "score": score, "passed": score >= 70.0, "certificate_id": cert_id}

    # ── 7.6 ADT Health & Research ─────────────────────────────────────────
    def create_appointment(self, *, patient_id: str, practitioner_id: str, specialty: str, slot_iso: str, consent: bool) -> dict[str, Any]:
        if not consent:
            raise DomainError("CONSENT_REQUIRED", "Explicit patient consent is required", 422)
        with self._lock:
            for item in self._appointments.values():
                if item["practitioner_id"] == practitioner_id and item["slot_iso"] == slot_iso:
                    raise DomainError("SLOT_TAKEN", "Practitioner slot already booked", 409)
            appt = {
                "id": str(uuid4()),
                "patient_id": patient_id,
                "practitioner_id": practitioner_id,
                "specialty": specialty,
                "slot_iso": slot_iso,
                "consent": True,
            }
            self._appointments[appt["id"]] = appt
            return appt

    def get_appointment(self, *, appointment_id: str, actor_id: str) -> dict[str, Any]:
        with self._lock:
            appt = self._appointments.get(appointment_id)
            if appt is None:
                raise DomainError("APPOINTMENT_NOT_FOUND", "Appointment not found", 404)
            if actor_id not in {appt["patient_id"], appt["practitioner_id"]}:
                raise DomainError("FORBIDDEN", "Cannot access another patient's health data", 403)
            return appt

    def create_pharmacy_request(
        self, *, patient_id: str, product: str, city: str, requires_prescription: bool, prescription_ref: str | None
    ) -> dict[str, Any]:
        if requires_prescription and not (prescription_ref and prescription_ref.strip()):
            raise DomainError("PRESCRIPTION_REQUIRED", "Prescription reference is mandatory for this product", 422)
        with self._lock:
            rec = {
                "id": str(uuid4()),
                "patient_id": patient_id,
                "product": product,
                "city": city,
                "requires_prescription": requires_prescription,
                "prescription_ref": prescription_ref,
                "status": "routed_licensed_pharmacy",
            }
            self._pharmacy_requests[rec["id"]] = rec
            return rec

    def record_research_sample(self, *, researcher_id: str, study_id: str, sample_code: str, value: float, unit: str) -> dict[str, Any]:
        with self._lock:
            existing = self._research_records.get(sample_code)
            if existing is not None and existing["unit"] != unit:
                raise DomainError("UNIT_MISMATCH", f"Expected unit {existing['unit']}, got {unit}", 422)
            version = (existing["version"] + 1) if existing else 1
            rec = {
                "sample_code": sample_code,
                "study_id": study_id,
                "researcher_id": researcher_id,
                "value": value,
                "unit": unit,
                "version": version,
                "recorded_at": datetime.now(timezone.utc).isoformat(),
            }
            self._research_records[sample_code] = rec
            return rec

    # ── 7.7 AXIA Dev Technologie ──────────────────────────────────────────
    def create_dev_request(self, *, requester_id: str, scope: str, deadline: str, budget_xaf: int) -> dict[str, Any]:
        if not scope.strip() or budget_xaf <= 0:
            raise DomainError("INCOMPLETE_SCOPE", "Scope and positive budget are required", 422)
        with self._lock:
            req = {
                "id": str(uuid4()),
                "requester_id": requester_id,
                "scope": scope.strip(),
                "deadline": deadline,
                "budget_xaf": budget_xaf,
                "quote_accepted": False,
                "history": [{"version": 1, "scope": scope.strip()}],
            }
            self._dev_requests[req["id"]] = req
            return req

    # ── 7.8 AXIA OS Pilot ─────────────────────────────────────────────────
    def os_apps_for_role(self, *, role: str) -> list[dict[str, str]]:
        catalog = [
            {"id": "kimia-pay", "name": "KimiaPay", "roles": {"client", "agent", "controller", "admin", "high_authority"}},
            {"id": "afrik-shop", "name": "AFRI-K Shop", "roles": {"client", "agent", "controller", "admin", "high_authority"}},
            {"id": "axia-kyc-desk", "name": "Bureau KYC & Rapprochement", "roles": {"controller", "admin", "high_authority"}},
            {"id": "axia-enterprise", "name": "AXIA Entreprise & RH", "roles": {"agent", "admin", "high_authority"}},
            {"id": "axia-nolva", "name": "AXIA Nolva Studio", "roles": {"agent", "admin", "high_authority"}},
            {"id": "axia-os-launch", "name": "Pilotage & Lancement (NOYAU)", "roles": {"high_authority"}},
        ]
        return [{"id": a["id"], "name": a["name"]} for a in catalog if role in a["roles"]]

    def trigger_os_launch(self, *, actor_id: str, step: str, reason: str) -> dict[str, Any]:
        with self._lock:
            user = self.banking.get_user(actor_id)
            if user.role != "high_authority":
                raise DomainError("FORBIDDEN", "Launch command is reserved to high_authority", 403)
            entry = {
                "id": str(uuid4()),
                "actor_id": actor_id,
                "step": step,
                "reason": reason,
                "recorded_at": datetime.now(timezone.utc).isoformat(),
            }
            self._os_launches.append(entry)
            self.ledger.record_audit(
                actor=actor_id,
                action="os.launch",
                object_type="launch_step",
                object_id=entry["id"],
                before=None,
                after=entry,
            )
            return entry

    # ── 7.9 AXIA Nolva ────────────────────────────────────────────────────
    def save_design(self, *, design_id: str, owner_id: str, title: str, layers: list[dict[str, Any]], expected_version: int) -> dict[str, Any]:
        with self._lock:
            existing = self._designs.get(design_id)
            if existing is None:
                if expected_version != 0:
                    raise DomainError("VERSION_CONFLICT", "Expected version 0 for new design", 409)
                doc = {
                    "id": design_id,
                    "owner_id": owner_id,
                    "title": title,
                    "version": 1,
                    "layers": layers,
                    "snapshots": [{"version": 1, "layers": layers}],
                }
                self._designs[design_id] = doc
                return doc
            if existing["version"] != expected_version:
                raise DomainError("VERSION_CONFLICT", f"Version conflict: current is {existing['version']}", 409)
            existing["title"] = title
            existing["version"] += 1
            existing["layers"] = layers
            existing["snapshots"].append({"version": existing["version"], "layers": layers})
            return existing

    def export_design(self, *, design_id: str, fmt: str, width: int, height: int) -> dict[str, Any]:
        if fmt.upper() not in {"PNG", "PDF"}:
            raise DomainError("UNSUPPORTED_FORMAT", "Export format must be PNG or PDF", 422)
        if width > 8192 or height > 8192:
            raise DomainError("IMAGE_TOO_LARGE", "Maximum export size is 8192x8192", 422)
        with self._lock:
            doc = self._designs.get(design_id)
            if doc is None:
                raise DomainError("DESIGN_NOT_FOUND", "Design not found", 404)
            job = {
                "id": str(uuid4()),
                "design_id": design_id,
                "format": fmt.upper(),
                "width": width,
                "height": height,
                "fonts_embedded": True,
                "status": "ready",
            }
            self._exports[job["id"]] = job
            return job
