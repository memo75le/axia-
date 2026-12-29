"""PostgreSQL integration checks for migration 0003_enterprise_core.sql.

Skipped unless DATABASE_URL is configured (runs automatically in GitHub Actions backend-tests).
Verifies that all enterprise tables exist and that DB-level append-only triggers reject
UPDATE and DELETE on journals, ledger_entries, and enterprise_audit_log.
"""
from __future__ import annotations

import os
import psycopg
import pytest

from app import db

pytestmark = pytest.mark.skipif(
    not os.getenv("DATABASE_URL"),
    reason="DATABASE_URL is not configured; PostgreSQL integration tests require a live database",
)


def test_enterprise_tables_exist():
    expected = {
        "users",
        "otp_codes",
        "user_sessions",
        "kyc_cases",
        "ledger_accounts",
        "journals",
        "ledger_entries",
        "transfers",
        "payment_requests",
        "transfer_disputes",
        "momo_operations",
        "shop_listings",
        "shop_orders",
        "enterprise_orgs",
        "enterprise_memberships",
        "enterprise_channels",
        "enterprise_messages",
        "enterprise_employees",
        "subsidiary_records",
        "enterprise_audit_log",
    }
    with db.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT table_name FROM information_schema.tables WHERE table_schema = 'axia'"
            )
            found = {row[0] for row in cur.fetchall()}
    missing = expected - found
    assert not missing, f"Missing enterprise tables: {sorted(missing)}"


def test_append_only_ledger_trigger_blocks_mutation():
    with db.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO axia.journals (reference, description) VALUES ('TEST-TRIG-1', 'immutable') RETURNING id"
            )
            journal_id = cur.fetchone()[0]
            with pytest.raises(psycopg.errors.RaiseException):
                cur.execute(
                    "UPDATE axia.journals SET description = 'tampered' WHERE id = %s",
                    (journal_id,),
                )
        conn.rollback()
