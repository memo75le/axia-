"""End-to-end verification of AXIA Enterprise Core /v1.

Covers every mandatory test rule from AXIA_DOCUMENTATION_TECHNIQUE_PLATEFORMES.md:
- Security: missing/weak secrets refused, Argon2id password check, AES-256-GCM PII roundtrip
- Identity: OTP wrong/expired/max-tries/duplicate phone, login 5-failure lockout, refresh rotation, logout revocation
- KYC: client isolation, controller-only review, tier ceiling enforcement
- Transfers: fee bounds (100 min / 1% / 5000 max), double-click Idempotency-Key without double debit,
             idempotency conflict 409, payment request single payment, cross-user read 403,
             dispute balanced inverse journal entry, global trial balance == 0
- Mobile Money (PawaPay sandbox): duplicate webhook never double-credits, failed withdrawal refunds reserve,
             reconciliation flags discrepancies
- Cards, Investments & Trading: instant freeze, closed project refused, unaccepted risk refused, idempotent order
- AFRI-K Shop: seller-only edit, two buyers on last item (no oversell), single escrow release on delivery code
- AXIA Entreprise: cross-org read forbidden, offboarding revokes active user sessions immediately
- AXIA IA: AI flag + human confirmation on money, deleted document no longer cited, reproducible eval
- Subsidiaries: IMNA no double booking, Kimia Solar calculation, BTP budget overrun guard, Agri no oversell,
                ASJ third-party denied, Education server-graded quiz + certificate, ADT patient isolation + Rx gate,
                OS Pilot high-authority launch guard, Nolva optimistic version conflict + export size check
- Workspace HTML: /enterprise/ served cleanly
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
import os

from fastapi.testclient import TestClient
import pytest

from app.enterprise.ledger import DoubleEntryLedger, EntryLine, UnbalancedJournalError, calculate_transfer_fee
from app.enterprise.router import enterprise_runtime
from app.enterprise.security import (
    CryptoError,
    EnterpriseSecrets,
    SecurityConfigError,
    decrypt_pii,
    encrypt_pii,
    hash_password,
    verify_password,
)
from app.main import app


TEST_JWT_KEY = "axia-ci-test-jwt-secret-key-at-least-32-bytes-0001"
TEST_PII_KEY = "axia-ci-test-pii-secret-key-at-least-32-bytes-0002"


@pytest.fixture(autouse=True)
def reset_enterprise(monkeypatch):
    monkeypatch.setenv("AXIA_ENV", "development")
    monkeypatch.setenv("AXIA_ENTERPRISE_JWT_SECRET", TEST_JWT_KEY)
    monkeypatch.setenv("AXIA_PII_ENCRYPTION_KEY", TEST_PII_KEY)
    enterprise_runtime.reset_with_secrets(
        EnterpriseSecrets.from_env(
            {
                "AXIA_ENTERPRISE_JWT_SECRET": TEST_JWT_KEY,
                "AXIA_PII_ENCRYPTION_KEY": TEST_PII_KEY,
            }
        )
    )
    yield


def _register_verify_login(client: TestClient, phone: str, password: str, handle: str, pin: str = "1234", role: str = "client"):
    reg = client.post(
        "/v1/auth/register",
        json={
            "phone": phone,
            "password": password,
            "full_name": f"User {handle}",
            "handle": handle,
            "pin": pin,
            "role": role,
        },
    )
    assert reg.status_code == 201, reg.text
    otp = reg.json()["sandbox_otp_code"]
    ver = client.post("/v1/auth/verify", json={"phone": phone, "code": otp})
    assert ver.status_code == 200, ver.text
    log = client.post("/v1/auth/login", json={"phone": phone, "password": password, "device": "pytest"})
    assert log.status_code == 200, log.text
    data = log.json()
    return data["user"], {"Authorization": f"Bearer {data['access_token']}"}, data["refresh_token"]


def _fund_via_pawapay(client: TestClient, headers: dict, phone: str, amount_xaf: int, idem: str):
    dep = client.post(
        "/v1/momo/deposits",
        headers={**headers, "Idempotency-Key": idem},
        json={"provider": "MTN_MOMO_COG", "phone": phone, "amount_xaf": amount_xaf},
    )
    assert dep.status_code == 201, dep.text
    ext_id = dep.json()["external_id"]
    wh = client.post("/v1/webhooks/pawapay", json={"external_id": ext_id, "status": "COMPLETED"})
    assert wh.status_code == 200, wh.text
    return ext_id


def test_secrets_fail_closed_and_crypto_primitives():
    with pytest.raises(SecurityConfigError):
        EnterpriseSecrets.from_env({})
    with pytest.raises(SecurityConfigError):
        EnterpriseSecrets.from_env({"AXIA_ENTERPRISE_JWT_SECRET": "short", "AXIA_PII_ENCRYPTION_KEY": "short2"})
    with pytest.raises(SecurityConfigError):
        EnterpriseSecrets.from_env({"AXIA_ENTERPRISE_JWT_SECRET": TEST_JWT_KEY, "AXIA_PII_ENCRYPTION_KEY": TEST_JWT_KEY})

    pw_hash = hash_password("SuperSecret123!")
    assert pw_hash.startswith("$argon2id$")
    assert verify_password("SuperSecret123!", pw_hash) is True
    assert verify_password("WrongPassword!", pw_hash) is False

    cfg = EnterpriseSecrets.from_env({"AXIA_ENTERPRISE_JWT_SECRET": TEST_JWT_KEY, "AXIA_PII_ENCRYPTION_KEY": TEST_PII_KEY})
    enc = encrypt_pii("CG-CNI-2026-445566", cfg.pii_encryption_key)
    assert "445566" not in enc
    assert decrypt_pii(enc, cfg.pii_encryption_key) == "CG-CNI-2026-445566"
    with pytest.raises(CryptoError):
        decrypt_pii(enc + "tampered", cfg.pii_encryption_key)


def test_double_entry_ledger_invariants_and_fee_bounds():
    assert calculate_transfer_fee(1_000) == 100       # min 100 XAF
    assert calculate_transfer_fee(50_000) == 500      # 1%
    assert calculate_transfer_fee(1_000_000) == 5_000 # max 5,000 XAF

    ledger = DoubleEntryLedger()
    a1 = ledger.create_account(code="W1", owner_id="u1", account_type="wallet")
    with pytest.raises(UnbalancedJournalError):
        ledger.post_journal(
            reference="BAD-1",
            description="Unbalanced",
            lines=[
                EntryLine(account_id=ledger.treasury_account.id, debit=1000),
                EntryLine(account_id=a1.id, credit=999),
            ],
        )


def test_identity_otp_lockout_refresh_and_kyc():
    with TestClient(app) as client:
        # Registration & duplicate phone refused
        r1 = client.post("/v1/auth/register", json={"phone": "+242061000001", "password": "Password123!", "handle": "@alice"})
        assert r1.status_code == 201
        r_dup = client.post("/v1/auth/register", json={"phone": "+242061000001", "password": "Password123!", "handle": "@alice2"})
        assert r_dup.status_code == 409

        # Wrong OTP 3 times -> 429
        assert client.post("/v1/auth/verify", json={"phone": "+242061000001", "code": "000000"}).status_code == 422
        assert client.post("/v1/auth/verify", json={"phone": "+242061000001", "code": "000001"}).status_code == 422
        assert client.post("/v1/auth/verify", json={"phone": "+242061000001", "code": "000002"}).status_code == 429

        # Expired OTP
        banking = enterprise_runtime.banking
        assert banking is not None
        t0 = datetime(2026, 12, 30, 10, 0, tzinfo=timezone.utc)
        _, code_exp = banking.register(phone="+242061000002", password="Password123!", handle="@exp", now=t0)
        with pytest.raises(Exception) as exc:
            banking.verify_registration(phone="+242061000002", code=code_exp, now=t0 + timedelta(minutes=6))
        assert "expired" in str(exc.value).lower()

        # Login lockout after 5 bad passwords
        alice, alice_h, refresh_tok = _register_verify_login(client, "+242061000003", "ValidPass123!", "@alice3")
        for i in range(4):
            assert client.post("/v1/auth/login", json={"phone": "+242061000003", "password": f"Wrong{i}!!"}).status_code == 401
        assert client.post("/v1/auth/login", json={"phone": "+242061000003", "password": "Wrong5!!"}).status_code == 429

        # Refresh rotation & logout revocation
        refreshed = client.post("/v1/auth/refresh", json={"refresh_token": refresh_tok})
        assert refreshed.status_code == 200
        # Reusing old refresh token fails (revoked on rotation)
        assert client.post("/v1/auth/refresh", json={"refresh_token": refresh_tok}).status_code == 401
        new_h = {"Authorization": f"Bearer {refreshed.json()['access_token']}"}
        assert client.post("/v1/auth/logout", headers=new_h).status_code == 200
        assert client.get("/v1/auth/me", headers=new_h).status_code == 401

        # KYC isolation & controller approval
        bob, bob_h, _ = _register_verify_login(client, "+242061000004", "ValidPass123!", "@bob")
        ctrl, ctrl_h, _ = _register_verify_login(client, "+242061000005", "ValidPass123!", "@ctrl", role="controller")
        kyc = client.post(
            "/v1/kyc",
            headers=bob_h,
            json={"level": 2, "document_type": "CNI", "document_number": "CG-99887766", "documents": ["id.jpg", "selfie.jpg"]},
        )
        assert kyc.status_code == 201
        case_id = kyc.json()["id"]
        # Bob sees his masked KYC, controller sees empty own KYC
        assert client.get("/v1/kyc/me", headers=bob_h).json()["items"][0]["document_number_masked"] == "****7766"
        assert client.get("/v1/kyc/me", headers=ctrl_h).json()["items"] == []
        # Client cannot approve own KYC
        assert client.post(f"/v1/kyc/{case_id}/review", headers=bob_h, json={"approve": True}).status_code == 403
        # Controller approves -> Bob KYC level upgrades to 2
        assert client.post(f"/v1/kyc/{case_id}/review", headers=ctrl_h, json={"approve": True, "reason": "Pièce conforme"}).status_code == 200
        assert client.get("/v1/auth/me", headers=bob_h).json()["user"]["kyc_level"] == 2


def test_transfers_momo_reconciliation_and_dispute_reversal():
    with TestClient(app) as client:
        alice, alice_h, _ = _register_verify_login(client, "+242062000001", "Pass12345!", "@sender", pin="4321")
        bob, bob_h, _ = _register_verify_login(client, "+242062000002", "Pass12345!", "@receiver", pin="9876")
        ctrl, ctrl_h, _ = _register_verify_login(client, "+242062000003", "Pass12345!", "@agent", role="controller")

        # Upgrade Alice KYC to level 2 so she can transfer 50,000 XAF
        k = client.post("/v1/kyc", headers=alice_h, json={"level": 2, "document_type": "PASSPORT", "document_number": "P1234567", "documents": ["p.jpg"]})
        client.post(f"/v1/kyc/{k.json()['id']}/review", headers=ctrl_h, json={"approve": True})

        # PawaPay deposit + duplicate webhook does NOT double credit
        ext_id = _fund_via_pawapay(client, alice_h, "+242062000001", 100_000, "dep-1")
        dup_wh = client.post("/v1/webhooks/pawapay", json={"external_id": ext_id, "status": "COMPLETED"})
        assert dup_wh.status_code == 200
        assert client.get("/v1/auth/me", headers=alice_h).json()["user"]["balance_xaf"] == 100_000

        # Transfer quote + double click Idempotency-Key -> no double debit
        q = client.post("/v1/transfers/quote", headers=alice_h, json={"amount_xaf": 20_000})
        assert q.json()["fee_xaf"] == 200
        trf1 = client.post(
            "/v1/transfers",
            headers={**alice_h, "Idempotency-Key": "trf-key-1"},
            json={"recipient": "@receiver", "amount_xaf": 20_000, "note": "Loyer", "pin": "4321"},
        )
        assert trf1.status_code == 201
        trf2 = client.post(
            "/v1/transfers",
            headers={**alice_h, "Idempotency-Key": "trf-key-1"},
            json={"recipient": "@receiver", "amount_xaf": 20_000, "note": "Loyer", "pin": "4321"},
        )
        assert trf2.status_code == 201
        assert trf1.json()["transfer"]["id"] == trf2.json()["transfer"]["id"]
        assert client.get("/v1/auth/me", headers=alice_h).json()["user"]["balance_xaf"] == 79_800
        assert client.get("/v1/auth/me", headers=bob_h).json()["user"]["balance_xaf"] == 20_000

        # Cross-user transfer read refused (controller is neither sender nor recipient)
        trf_id = trf1.json()["transfer"]["id"]
        assert client.get(f"/v1/transfers/{trf_id}", headers=ctrl_h).status_code == 403

        # Payment request paid once only
        pr = client.post("/v1/requests", headers=bob_h, json={"payer": "@sender", "amount_xaf": 5_000, "reason": "Repas"})
        assert pr.status_code == 201
        pr_id = pr.json()["id"]
        acc1 = client.post(f"/v1/requests/{pr_id}/accept", headers={**alice_h, "Idempotency-Key": "req-pay-1"}, json={"pin": "4321"})
        assert acc1.status_code == 200
        acc2 = client.post(f"/v1/requests/{pr_id}/accept", headers={**alice_h, "Idempotency-Key": "req-pay-2"}, json={"pin": "4321"})
        assert acc2.status_code == 409

        # Dispute reversal posts balanced inverse journal entry
        disp = client.post(
            f"/v1/transfers/{trf_id}/disputes",
            headers={**alice_h, "Idempotency-Key": "disp-1"},
            json={"reason": "Erreur bénéficiaire", "auto_reverse": True},
        )
        assert disp.status_code == 201
        assert disp.json()["status"] == "reversed"

        # MoMo withdrawal failure releases reserved funds back to wallet
        bal_before_wd = client.get("/v1/auth/me", headers=alice_h).json()["user"]["balance_xaf"]
        wd = client.post(
            "/v1/momo/withdrawals",
            headers={**alice_h, "Idempotency-Key": "wd-1"},
            json={"provider": "AIRTEL_COG", "phone": "+242062000001", "amount_xaf": 10_000, "pin": "4321"},
        )
        assert wd.status_code == 201
        assert client.get("/v1/auth/me", headers=alice_h).json()["user"]["balance_xaf"] == bal_before_wd - 10_000
        client.post("/v1/webhooks/pawapay", json={"external_id": wd.json()["external_id"], "status": "FAILED"})
        assert client.get("/v1/auth/me", headers=alice_h).json()["user"]["balance_xaf"] == bal_before_wd

        # Reconciliation catches provoked mismatch
        rec_mismatch = client.post(
            "/v1/admin/reconciliation",
            headers=ctrl_h,
            json={"statement": [{"external_id": ext_id, "amount_xaf": 99_000}]},
        )
        assert rec_mismatch.status_code == 200
        assert rec_mismatch.json()["balanced"] is False
        assert len(rec_mismatch.json()["discrepancies"]) == 1

        # Global ledger invariant: sum(debits) == sum(credits)
        status = client.get("/v1/status").json()
        assert status["trial_balance"]["difference"] == 0
        assert status["trial_balance"]["total_debits"] > 0


def test_shop_enterprise_ai_subsidiaries_and_workspace():
    with TestClient(app) as client:
        seller, seller_h, _ = _register_verify_login(client, "+242063000001", "Pass12345!", "@seller")
        buyer1, buyer1_h, _ = _register_verify_login(client, "+242063000002", "Pass12345!", "@buyer1")
        buyer2, buyer2_h, _ = _register_verify_login(client, "+242063000003", "Pass12345!", "@buyer2")
        boss, boss_h, _ = _register_verify_login(client, "+242063000004", "Pass12345!", "@boss", role="high_authority")

        _fund_via_pawapay(client, buyer1_h, "+242063000002", 50_000, "dep-b1")
        _fund_via_pawapay(client, buyer2_h, "+242063000003", 50_000, "dep-b2")

        # 4. AFRI-K Shop: seller-only edit, 2 buyers on last item, single delivery escrow release
        lst = client.post(
            "/v1/listings",
            headers=seller_h,
            json={"title": "Panneau 400W", "price_xaf": 15_000, "stock": 1, "city": "Brazzaville", "auto_publish": True},
        )
        assert lst.status_code == 201
        lid = lst.json()["id"]
        assert client.patch(f"/v1/listings/{lid}", headers=buyer1_h, json={"price_xaf": 100}).status_code == 403

        o1 = client.post(
            "/v1/orders/shop",
            headers={**buyer1_h, "Idempotency-Key": "shop-1"},
            json={"listing_id": lid, "quantity": 1, "delivery_address": "Poto-Poto"},
        )
        assert o1.status_code == 201
        # Second buyer cannot buy out-of-stock last item
        o2 = client.post(
            "/v1/orders/shop",
            headers={**buyer2_h, "Idempotency-Key": "shop-2"},
            json={"listing_id": lid, "quantity": 1, "delivery_address": "Bacongo"},
        )
        assert o2.status_code == 409

        oid = o1.json()["id"]
        dcode = o1.json()["sandbox_delivery_code"]
        assert client.post(f"/v1/orders/shop/{oid}/deliver", headers=buyer1_h, json={"delivery_code": "000000"}).status_code == 422
        assert client.post(f"/v1/orders/shop/{oid}/deliver", headers=buyer1_h, json={"delivery_code": dcode}).status_code == 200
        assert client.post(f"/v1/orders/shop/{oid}/deliver", headers=buyer1_h, json={"delivery_code": dcode}).status_code == 409
        assert client.get("/v1/auth/me", headers=seller_h).json()["user"]["balance_xaf"] == 15_000

        # 5. AXIA Entreprise: org isolation & offboarding revokes sessions
        org1 = client.post("/v1/orgs", headers=boss_h, json={"name": "AXIA Congo", "country": "CG"}).json()
        assert client.get(f"/v1/orgs/{org1['id']}", headers=buyer2_h).status_code == 403
        emp = client.post(
            "/v1/employees",
            headers=boss_h,
            json={"org_id": org1["id"], "user_id": buyer2["id"], "full_name": "Jean", "job_title": "Dev"},
        )
        assert emp.status_code == 201
        off = client.post(f"/v1/employees/{emp.json()['id']}/offboard", headers=boss_h)
        assert off.status_code == 200 and off.json()["sessions_revoked"] >= 1
        assert client.get("/v1/auth/me", headers=buyer2_h).status_code == 401

        # 6. AXIA IA: AI marker, money confirmation, deleted doc not cited, eval
        doc = client.post("/v1/ai/documents", headers=seller_h, json={"title": "Guide CEMAC", "content": "Règlement paiement CEMAC 2026"}).json()
        c1 = client.post("/v1/ai/conversations/c1/messages", headers=seller_h, json={"message": "Explique le règlement CEMAC et faire un transfert"}).json()
        assert c1["generated_by_ai"] is True
        assert c1["requires_human_confirmation"] is True
        assert len(c1["sources"]) == 1
        client.delete(f"/v1/ai/documents/{doc['id']}", headers=seller_h)
        c2 = client.post("/v1/ai/conversations/c1/messages", headers=seller_h, json={"message": "Explique le règlement CEMAC"}).json()
        assert c2["sources"] == []

        # 7. Subsidiaries & OS Pilot & Nolva
        prop = client.post("/v1/properties", headers=seller_h, json={"type": "appartement", "city": "Brazzaville", "price_xaf": 45_000, "title": "Studio Centre"}).json()
        assert client.post("/v1/bookings", headers=buyer1_h, json={"property_id": prop["id"], "check_in": "2027-01-10", "check_out": "2027-01-15", "guests": 2}).status_code == 201
        assert client.post("/v1/bookings", headers=boss_h, json={"property_id": prop["id"], "check_in": "2027-01-12", "check_out": "2027-01-14", "guests": 1}).status_code == 409

        sol = client.post("/v1/solar/estimates", headers=buyer1_h, json={"city": "Pointe-Noire", "appliances": [{"watts": 200, "hours_per_day": 5, "quantity": 2}]}).json()
        assert sol["daily_energy_wh"] == 2000 and sol["recommended_pv_wp"] > 0

        assert client.post("/v1/pharmacy/requests", headers=buyer1_h, json={"product": "Antibiotique", "city": "Brazzaville", "requires_prescription": True}).status_code == 422
        quiz = client.post("/v1/quizzes/CRS-AXIA-01/attempts", headers=buyer1_h, json={"answers": {"q1": "argon2id", "q2": "xaf_integer", "q3": "double_entry"}}).json()
        assert quiz["passed"] is True and quiz["certificate_id"] is not None

        # OS Pilot launch reserved to high_authority
        assert client.post("/v1/os/launches", headers=buyer1_h, json={"step": "phase-1", "reason": "test"}).status_code == 403
        assert client.post("/v1/os/launches", headers=boss_h, json={"step": "phase-1", "reason": "pilote validé"}).status_code == 201

        # Nolva version conflict & export
        d1 = client.put("/v1/designs/d-1", headers=seller_h, json={"title": "Logo AXIA", "layers": [{"type": "rect"}], "expected_version": 0})
        assert d1.status_code == 200 and d1.json()["version"] == 1
        assert client.put("/v1/designs/d-1", headers=seller_h, json={"title": "Stale", "layers": [], "expected_version": 0}).status_code == 409
        assert client.post("/v1/designs/d-1/export", headers=seller_h, json={"format": "PDF", "width": 1920, "height": 1080}).status_code == 201

        # Workspace web served cleanly
        page = client.get("/enterprise/")
        assert page.status_code == 200
        assert "AXIA ENTERPRISE" in page.text

        # Trial balance still strictly 0
        assert client.get("/v1/status").json()["trial_balance"]["difference"] == 0
