from fastapi.testclient import TestClient

from app.core.authentication import Principal, get_current_principal
from app.core.platform_engineering import (
    build_platform_engineering_profile,
)
from app.core.polyglot_catalog import list_polyglot_languages
from app.main import app


def _viewer():
    return Principal(
        identity_id="00000000-0000-0000-0000-000000000001",
        subject="engineering-profile-test",
        organization_id="00000000-0000-0000-0000-000000000002",
        role="viewer",
    )


def test_engineering_profile_covers_every_platform():
    for number in range(1, 21):
        code = f"MP{number:02}"
        profile = build_platform_engineering_profile(code)
        assert profile["code"] == code
        assert "DDD" in " ".join(profile["architecture"]).upper() or "DOMAIN-DRIVEN" in " ".join(profile["architecture"]).upper()
        assert "TDD" in " ".join(profile["delivery_practices"]).upper()
        assert "security scanning" in " ".join(profile["quality_gates"]).lower()
        assert "real-world side effects" in " ".join(profile["operational_controls"]).lower()


def test_engineering_endpoint_returns_profile(monkeypatch):
    monkeypatch.setattr(
        "app.main.db.get_platform",
        lambda code: {"code": code, "name": "Test"},
    )
    app.dependency_overrides[get_current_principal] = _viewer
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP01/engineering")
        assert response.status_code == 200
        body = response.json()
        assert body["code"] == "MP01"
        assert body["implementation_status"] == "engineering-baseline"
        assert "TypeScript" in body["primary_languages"]
    finally:
        app.dependency_overrides.clear()


def test_engineering_endpoint_returns_404_for_unknown_platform(monkeypatch):
    monkeypatch.setattr(
        "app.main.db.get_platform",
        lambda code: None,
    )
    app.dependency_overrides[get_current_principal] = _viewer
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP99/engineering")
        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_engineering_endpoint_requires_authentication():
    with TestClient(app) as client:
        response = client.get("/api/v1/platforms/MP01/engineering")
    assert response.status_code == 401


def test_polyglot_catalog_covers_language_domains():
    items = list_polyglot_languages()
    domains = {item["domain"] for item in items}
    assert {
        "Backend / API",
        "Frontend web",
        "Mobile",
        "Data / IA",
        "Infra / DevOps",
        "Tests",
        "Sécurité",
        "Blockchain",
        "IoT / embarqué",
        "Legacy / migration",
        "Sécurité",
        "DSL / config",
    }.issubset(domains)


def test_polyglot_catalog_endpoint():
    app.dependency_overrides[get_current_principal] = _viewer
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/engineering/languages")
        assert response.status_code == 200
        body = response.json()
        assert body["count"] == len(body["items"])
        assert {item["language"] for item in body["items"]} >= {
            "Python",
            "Go",
            "Java",
            "Rust",
            "JavaScript",
            "SQL",
            "Bash",
            "HCL",
            "Solidity",
            "COBOL",
        }
    finally:
        app.dependency_overrides.clear()
