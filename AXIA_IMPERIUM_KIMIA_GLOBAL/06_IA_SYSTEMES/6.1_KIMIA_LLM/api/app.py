"""AXIA KIMIA LLM gateway: OpenAI-compatible proxy for a self-hosted Ollama model.

This service does not train or contain model weights. It exposes a stable,
authenticated API for Hermes and forwards inference requests to Ollama.
"""
from __future__ import annotations

import hmac
import os
from typing import Any, AsyncIterator

import httpx
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import Response, StreamingResponse

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434").rstrip("/")
KIMIA_MODEL = os.getenv("KIMIA_MODEL", "qwen3.8:27b")
KIMIA_API_KEY = os.getenv("KIMIA_API_KEY", "")
ALLOW_UNAUTHENTICATED_LOCAL = os.getenv("ALLOW_UNAUTHENTICATED_LOCAL", "false").lower() == "true"
UPSTREAM_TIMEOUT_SECONDS = float(os.getenv("UPSTREAM_TIMEOUT_SECONDS", "180"))


def authorize(authorization: str | None) -> None:
    """Require a configured bearer key unless local unauthenticated mode is explicit."""
    if not KIMIA_API_KEY:
        if ALLOW_UNAUTHENTICATED_LOCAL:
            return
        raise HTTPException(status_code=503, detail="KIMIA_API_KEY is not configured")
    expected = f"Bearer {KIMIA_API_KEY}"
    if not authorization or not hmac.compare_digest(authorization, expected):
        raise HTTPException(status_code=401, detail="Invalid or missing bearer token")


def prepare_chat_payload(body: dict[str, Any]) -> dict[str, Any]:
    """Validate the minimal chat contract and pin inference to the configured model."""
    if not isinstance(body, dict):
        raise ValueError("Request body must be a JSON object")
    messages = body.get("messages")
    if not isinstance(messages, list) or not messages:
        raise ValueError("'messages' must be a non-empty array")
    requested_model = body.get("model")
    if requested_model and requested_model not in {KIMIA_MODEL, "axia-kimia"}:
        raise ValueError(f"Model '{requested_model}' is not enabled")
    payload = dict(body)
    payload["model"] = KIMIA_MODEL
    return payload


app = FastAPI(
    title="AXIA KIMIA LLM Gateway",
    version="0.1.0",
    description="Authenticated OpenAI-compatible inference gateway for self-hosted models.",
)


@app.get("/health/live")
async def live() -> dict[str, str]:
    return {"status": "alive", "service": "axia-kimia-llm"}


@app.get("/health/ready")
async def ready() -> dict[str, Any]:
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"{OLLAMA_BASE_URL}/api/tags")
            response.raise_for_status()
            installed = {
                item.get("name") for item in response.json().get("models", [])
                if isinstance(item, dict)
            }
        model_available = KIMIA_MODEL in installed or f"{KIMIA_MODEL}:latest" in installed
        if not model_available:
            raise HTTPException(
                status_code=503,
                detail={"status": "not_ready", "reason": "configured_model_not_pulled", "model": KIMIA_MODEL},
            )
        return {"status": "ready", "model": KIMIA_MODEL, "upstream": "ollama"}
    except HTTPException:
        raise
    except (httpx.HTTPError, ValueError) as exc:
        raise HTTPException(status_code=503, detail=f"Ollama unavailable: {type(exc).__name__}") from exc


@app.get("/v1/models")
async def models(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    authorize(authorization)
    return {
        "object": "list",
        "data": [{"id": KIMIA_MODEL, "object": "model", "owned_by": "axia-kimia"}],
    }


@app.post("/v1/chat/completions")
async def chat_completions(
    body: dict[str, Any],
    authorization: str | None = Header(default=None),
) -> Response:
    authorize(authorization)
    try:
        payload = prepare_chat_payload(body)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    timeout = httpx.Timeout(UPSTREAM_TIMEOUT_SECONDS, connect=10.0)
    client = httpx.AsyncClient(timeout=timeout)
    try:
        request = client.build_request(
            "POST",
            f"{OLLAMA_BASE_URL}/v1/chat/completions",
            json=payload,
        )
        upstream = await client.send(request, stream=bool(payload.get("stream", False)))
    except httpx.HTTPError as exc:
        await client.aclose()
        raise HTTPException(status_code=502, detail=f"Inference upstream error: {type(exc).__name__}") from exc

    if upstream.status_code >= 400:
        detail = (await upstream.aread()).decode("utf-8", errors="replace")[:2000]
        status_code = upstream.status_code
        await upstream.aclose()
        await client.aclose()
        raise HTTPException(status_code=status_code, detail=detail)

    if payload.get("stream", False):
        async def relay() -> AsyncIterator[bytes]:
            try:
                async for chunk in upstream.aiter_raw():
                    yield chunk
            finally:
                await upstream.aclose()
                await client.aclose()

        return StreamingResponse(
            relay(),
            status_code=upstream.status_code,
            media_type=upstream.headers.get("content-type", "text/event-stream"),
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
        )

    content = await upstream.aread()
    media_type = upstream.headers.get("content-type", "application/json")
    status_code = upstream.status_code
    await upstream.aclose()
    await client.aclose()
    return Response(content=content, status_code=status_code, media_type=media_type)
