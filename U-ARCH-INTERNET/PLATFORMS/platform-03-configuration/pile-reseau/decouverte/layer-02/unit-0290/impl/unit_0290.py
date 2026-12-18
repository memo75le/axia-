from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0290Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0290Result:
    if not key:
        raise ValueError("E_UNIT_0290_INVALID")
    if not value:
        raise ValueError("E_UNIT_0290_INVALID")
    return Unit0290Result(key=key, value=value)
