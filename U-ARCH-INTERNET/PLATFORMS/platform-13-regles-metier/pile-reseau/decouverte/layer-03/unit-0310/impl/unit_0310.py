from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0310Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0310Result:
    if not key:
        raise ValueError("E_UNIT_0310_INVALID")
    if not value:
        raise ValueError("E_UNIT_0310_INVALID")
    return Unit0310Result(key=key, value=value)
