"""Real PostgreSQL integration checks; skipped unless DATABASE_URL is configured."""
import os
import pytest

from app import db

pytestmark = pytest.mark.skipif(
    not os.getenv("DATABASE_URL"),
    reason="DATABASE_URL is not configured; PostgreSQL integration tests require a live database",
)


def test_database_connection_is_ready():
    assert db.check_database() is True


def test_seeded_platform_registry_contains_all_canonical_platforms():
    items = db.list_platforms()
    assert len(items) == 20
    assert [item["code"] for item in items] == [f"MP{i:02d}" for i in range(1, 21)]
    assert items[0]["name"] == "AXIA Finance"
    assert items[-1]["name"] == "AXIA Exploration"
