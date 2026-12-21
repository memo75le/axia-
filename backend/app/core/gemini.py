"""Server-side Gemini Developer API adapter for AXIA."""
from __future__ import annotations

import os


class GeminiNotConfigured(RuntimeError):
    """Raised when Gemini credentials or model configuration are missing."""


class GeminiProviderError(RuntimeError):
    """Raised when the Gemini provider fails."""


def generate_text(*, prompt: str, system_instruction: str, model: str | None = None) -> str:
    """Generate text using Google's official Gen AI SDK.

    The API key is read only from the server environment. Never pass it from a client.
    """
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    selected_model = (model or os.getenv("GEMINI_MODEL", "")).strip()
    if not api_key:
        raise GeminiNotConfigured("GEMINI_API_KEY is not configured")
    if not selected_model:
        raise GeminiNotConfigured("GEMINI_MODEL is not configured")

    try:
        from google import genai
        from google.genai import types

        with genai.Client(api_key=api_key) as client:
            response = client.models.generate_content(
                model=selected_model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.2,
                ),
            )
        text = getattr(response, "text", None)
        if not isinstance(text, str) or not text.strip():
            raise GeminiProviderError("Gemini returned an empty response")
        return text.strip()
    except GeminiNotConfigured:
        raise
    except GeminiProviderError:
        raise
    except Exception as exc:
        raise GeminiProviderError("Gemini request failed") from exc
