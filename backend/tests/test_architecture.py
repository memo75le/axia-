from fastapi.testclient import TestClient

from app.core.architecture import architecture_inventory, architecture_summary
from app.core.authentication import Principal, get_current_principal
from app.main import app


def _viewer():
    return Principal(
        identity_id="00000000-0000-0000-0000-000000000001",
        subject="architecture-test",
        organization_id="00000000-0000-0000-0000-000000000002",
        role="viewer",
    )


def test_architecture_inventory_contains_all_major_domains():
    inventory = architecture_inventory()
    domains = {item["domain"] for item in inventory}
    assert {
        "style",
        "edge",
        "frontend",
        "mobile",
        "backend",
        "data",
        "identity",
        "infrastructure",
        "observability",
        "security",
        "resilience",
        "quality",
        "idp",
        "finops",
    }.issubset(domains)
    assert all("evidence" in item for item in inventory)
    assert all(item["status"] in {"implemented", "baseline", "partial", "planned"} for item in inventory)


def test_architecture_summary_marks_platform_as_not_production_deployed():
    summary = architecture_summary()
    assert summary["count"] == len(summary["components"])
    assert summary["production_deployment"] is False
    assert summary["current_boundary"] == "development-foundation"


def test_architecture_endpoint_requires_authentication():
    with TestClient(app) as client:
        response = client.get("/api/v1/architecture")
    assert response.status_code == 401


def test_architecture_endpoint_returns_inventory_for_viewer():
    app.dependency_overrides[get_current_principal] = _viewer
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/architecture")
        assert response.status_code == 200
        body = response.json()
        assert body["count"] == len(body["components"])
        assert body["production_deployment"] is False
    finally:
        app.dependency_overrides.clear()
