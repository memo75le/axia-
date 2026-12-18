from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0451Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0451Result:
    if not key:
        raise ValueError("E_UNIT_0451_INVALID")
    if not value:
        raise ValueError("E_UNIT_0451_INVALID")
    return Unit0451Result(key=key, value=value)
