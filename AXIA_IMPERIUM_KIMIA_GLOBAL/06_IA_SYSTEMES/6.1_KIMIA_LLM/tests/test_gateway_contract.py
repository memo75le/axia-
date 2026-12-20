import sys
from pathlib import Path

import pytest

API_DIR = Path(__file__).resolve().parents[1] / "api"
sys.path.insert(0, str(API_DIR))

from app import KIMIA_MODEL, prepare_chat_payload  # noqa: E402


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
