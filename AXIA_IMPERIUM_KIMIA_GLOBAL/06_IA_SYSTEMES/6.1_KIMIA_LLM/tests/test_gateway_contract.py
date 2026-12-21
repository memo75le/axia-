import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

API_DIR = Path(__file__).resolve().parents[1] / "api"
sys.path.insert(0, str(API_DIR))

import app as gateway  # noqa: E402

KIMIA_MODEL = gateway.KIMIA_MODEL
prepare_chat_payload = gateway.prepare_chat_payload
client = TestClient(gateway.app)


def test_accepts_configured_model():
    payload = prepare_chat_payload({
        "model": KIMIA_MODEL,
        "messages": [{"role": "user", "content": "Bonjour"}],
        "stream": True,
    })
    assert payload["model"] == KIMIA_MODEL
    assert payload["stream"] is True


def test_accepts_axia_alias_and_pins_upstream_model():
    payload = prepare_chat_payload({
        "model": "axia-kimia",
        "messages": [{"role": "user", "content": "Bonjour"}],
    })
    assert payload["model"] == KIMIA_MODEL


def test_rejects_unapproved_model():
    with pytest.raises(ValueError, match="not enabled"):
        prepare_chat_payload({
            "model": "unapproved-model",
            "messages": [{"role": "user", "content": "Bonjour"}],
        })


@pytest.mark.parametrize("messages", [None, [], "invalid"])
def test_rejects_missing_or_invalid_messages(messages):
    with pytest.raises(ValueError, match="messages"):
        prepare_chat_payload({"messages": messages})


def test_models_endpoint_rejects_missing_and_invalid_bearer(monkeypatch):
    monkeypatch.setattr(gateway, "KIMIA_API_KEY", "test-secret")
    monkeypatch.setattr(gateway, "ALLOW_UNAUTHENTICATED_LOCAL", False)

    assert client.get("/v1/models").status_code == 401
    assert client.get("/v1/models", headers={"Authorization": "Bearer wrong"}).status_code == 401


def test_models_endpoint_accepts_configured_bearer(monkeypatch):
    monkeypatch.setattr(gateway, "KIMIA_API_KEY", "test-secret")
    monkeypatch.setattr(gateway, "ALLOW_UNAUTHENTICATED_LOCAL", False)

    response = client.get(
        "/v1/models",
        headers={"Authorization": "Bearer test-secret"},
    )
    assert response.status_code == 200
    assert response.json()["data"][0]["id"] == KIMIA_MODEL


def test_gateway_fails_closed_without_key_by_default(monkeypatch):
    monkeypatch.setattr(gateway, "KIMIA_API_KEY", "")
    monkeypatch.setattr(gateway, "ALLOW_UNAUTHENTICATED_LOCAL", False)

    response = client.get("/v1/models")
    assert response.status_code == 503
