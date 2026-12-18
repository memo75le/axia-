from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0066Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0066Result:
    if not key:
        raise ValueError("E_UNIT_0066_INVALID")
    if not value:
        raise ValueError("E_UNIT_0066_INVALID")
    return Unit0066Result(key=key, value=value)
