from dataclasses import dataclass
from typing import Final

PLATFORM_ID: Final[str] = "07"
RESPONSIBILITY: Final[str] = "index-recherche"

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
