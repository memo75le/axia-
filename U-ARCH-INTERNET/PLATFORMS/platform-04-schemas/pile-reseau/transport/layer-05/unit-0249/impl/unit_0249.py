from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0249Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0249Result:
    if not key:
        raise ValueError("E_UNIT_0249_INVALID")
    if not value:
        raise ValueError("E_UNIT_0249_INVALID")
    return Unit0249Result(key=key, value=value)
