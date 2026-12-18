from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0225Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0225Result:
    if not key:
        raise ValueError("E_UNIT_0225_INVALID")
    if not value:
        raise ValueError("E_UNIT_0225_INVALID")
    return Unit0225Result(key=key, value=value)
