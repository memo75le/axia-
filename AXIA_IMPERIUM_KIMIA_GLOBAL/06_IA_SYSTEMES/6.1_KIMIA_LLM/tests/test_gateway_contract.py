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


class FakeUpstreamResponse:
    def __init__(self, status_code=200, body=b'{"id":"fake-response"}', chunks=None):
        self.status_code = status_code
        self.headers = {
            "content-type": "text/event-stream" if chunks is not None else "application/json"
        }
        self.body = body
        self.chunks = chunks or []
        self.closed = False

    async def aread(self):
        return self.body

    async def aclose(self):
        self.closed = True

    async def aiter_raw(self):
        for chunk in self.chunks:
            yield chunk


class FakeAsyncClient:
    instances = []
    response_factory = None

    def __init__(self, timeout):
        self.timeout = timeout
        self.request = None
        self.stream = False
        self.closed = False
        self.upstream = None
        self.__class__.instances.append(self)

    def build_request(self, method, url, json):
        self.request = {"method": method, "url": url, "json": json}
        return self.request

    async def send(self, request, stream=False):
        self.stream = stream
        self.upstream = self.__class__.response_factory()
        return self.upstream

    async def aclose(self):
        self.closed = True


def _install_fake_upstream(monkeypatch, response_factory):
    FakeAsyncClient.instances = []
    FakeAsyncClient.response_factory = response_factory
    monkeypatch.setattr(gateway.httpx, "AsyncClient", FakeAsyncClient)
    monkeypatch.setattr(gateway, "KIMIA_API_KEY", "test-secret")
    monkeypatch.setattr(gateway, "ALLOW_UNAUTHENTICATED_LOCAL", False)


def test_chat_completion_forwards_pinned_model_and_returns_upstream_body(monkeypatch):
    _install_fake_upstream(
        monkeypatch,
        lambda: FakeUpstreamResponse(body=b'{"choices":[{"message":{"content":"Bonjour"}}]}'),
    )
    response = client.post(
        "/v1/chat/completions",
        headers={"Authorization": "Bearer test-secret"},
        json={
            "model": "axia-kimia",
            "messages": [{"role": "user", "content": "Bonjour"}],
        },
    )

    assert response.status_code == 200
    assert response.json()["choices"][0]["message"]["content"] == "Bonjour"
    upstream_client = FakeAsyncClient.instances[-1]
    assert upstream_client.request["url"].endswith("/v1/chat/completions")
    assert upstream_client.request["json"]["model"] == KIMIA_MODEL
    assert upstream_client.closed is True
    assert upstream_client.upstream.closed is True


def test_chat_completion_returns_upstream_error_without_leaking_credentials(monkeypatch):
    _install_fake_upstream(
        monkeypatch,
        lambda: FakeUpstreamResponse(status_code=400, body=b'{"error":"invalid request"}'),
    )
    response = client.post(
        "/v1/chat/completions",
        headers={"Authorization": "Bearer test-secret"},
        json={
            "model": KIMIA_MODEL,
            "messages": [{"role": "user", "content": "Bonjour"}],
        },
    )

    assert response.status_code == 400
    assert "invalid request" in response.json()["detail"]
    assert "test-secret" not in response.text
    upstream_client = FakeAsyncClient.instances[-1]
    assert upstream_client.closed is True
    assert upstream_client.upstream.closed is True


def test_chat_completion_relays_stream_and_closes_upstream(monkeypatch):
    _install_fake_upstream(
        monkeypatch,
        lambda: FakeUpstreamResponse(
            chunks=[b'data: {"choices":[]}\n\n', b"data: [DONE]\n\n"]
        ),
    )
    response = client.post(
        "/v1/chat/completions",
        headers={"Authorization": "Bearer test-secret"},
        json={
            "model": KIMIA_MODEL,
            "messages": [{"role": "user", "content": "Bonjour"}],
            "stream": True,
        },
    )

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/event-stream")
    assert response.content == b'data: {"choices":[]}\n\ndata: [DONE]\n\n'
    upstream_client = FakeAsyncClient.instances[-1]
    assert upstream_client.stream is True
    assert upstream_client.closed is True
    assert upstream_client.upstream.closed is True
