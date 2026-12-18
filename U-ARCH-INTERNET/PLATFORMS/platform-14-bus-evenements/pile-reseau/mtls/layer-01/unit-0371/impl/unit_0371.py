from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0371Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0371Result:
    if not key:
        raise ValueError("E_UNIT_0371_INVALID")
    if not value:
        raise ValueError("E_UNIT_0371_INVALID")
    return Unit0371Result(key=key, value=value)
