#!/usr/bin/env python3
"""Portable AXIA polyglot smoke check."""

from platform import python_version


def canonical_status(code: str) -> dict[str, str]:
    if len(code) != 4 or not code.startswith("MP"):
        raise ValueError("invalid AXIA platform code")
    return {"code": code.upper(), "status": "engineering-only"}


if __name__ == "__main__":
    print(
        {
            "language": "Python",
            "version": python_version(),
            "check": canonical_status("MP01"),
        }
    )
