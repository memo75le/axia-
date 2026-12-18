from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0472Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0472Result:
    if not key:
        raise ValueError("E_UNIT_0472_INVALID")
    if not value:
        raise ValueError("E_UNIT_0472_INVALID")
    return Unit0472Result(key=key, value=value)
