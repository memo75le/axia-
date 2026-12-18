from dataclasses import dataclass
from typing import Final

PLATFORM_ID: Final[str] = "16"
RESPONSIBILITY: Final[str] = "notifications"

@dataclass(frozen=True)
class AtomicResult:
    key: str
    value: str
    replay_safe: bool = True

def execute_atomic(key: str, value: str) -> AtomicResult:
    if not key:
        raise ValueError("E_EMPTY_KEY")
    if not value:
        raise ValueError("E_EMPTY_VALUE")
    return AtomicResult(key=key, value=value)
