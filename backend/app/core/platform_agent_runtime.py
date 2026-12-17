"""Validate bounded source-code proposals produced by platform agents."""
from __future__ import annotations

import json
from typing import Any


MAX_PROPOSAL_FILES = 8
MAX_FILE_BYTES = 64_000
MAX_PROPOSAL_BYTES = 200_000
ALLOWED_PLATFORM_AREAS = frozenset({"api", "web", "domain", "tests"})


class InvalidAgentProposal(ValueError):
    """Raised when an agent response is not a safe, well-formed code proposal."""


def validate_code_proposal(output: str, platform_code: str) -> dict[str, Any]:
    try:
        proposal = json.loads(output)
    except json.JSONDecodeError as exc:
        raise InvalidAgentProposal("agent returned invalid JSON") from exc

    if not isinstance(proposal, dict) or not isinstance(proposal.get("summary"), str):
        raise InvalidAgentProposal("proposal must include a summary and files")
    files = proposal.get("files")
    if not isinstance(files, list) or not 1 <= len(files) <= MAX_PROPOSAL_FILES:
        raise InvalidAgentProposal("proposal must contain between 1 and 8 files")

    validated_files: list[dict[str, str]] = []
    seen_paths: set[str] = set()
    total_bytes = 0
    for item in files:
        if not isinstance(item, dict):
            raise InvalidAgentProposal("each proposed file must be an object")
        path, content = item.get("path"), item.get("content")
        if not isinstance(path, str) or not isinstance(content, str):
            raise InvalidAgentProposal("each proposed file needs a path and string content")
        parts = path.split("/")
        if (
            path.startswith("/")
            or "\\" in path
            or len(parts) < 2
            or any(part in {"", ".", ".."} for part in parts)
            or parts[0] not in ALLOWED_PLATFORM_AREAS
        ):
            raise InvalidAgentProposal("proposed paths must stay inside api/, web/, domain/ or tests/")
        if path in seen_paths:
            raise InvalidAgentProposal("proposal contains duplicate paths")
        encoded_size = len(content.encode("utf-8"))
        if encoded_size > MAX_FILE_BYTES:
            raise InvalidAgentProposal("a proposed file exceeds the 64 KB limit")
        total_bytes += encoded_size
        if total_bytes > MAX_PROPOSAL_BYTES:
            raise InvalidAgentProposal("proposal exceeds the 200 KB total limit")
        seen_paths.add(path)
        validated_files.append(
            {"path": f"platforms/{platform_code}/{path}", "content": content}
        )

    return {
        "summary": proposal["summary"][:2_000],
        "files": validated_files,
    }
