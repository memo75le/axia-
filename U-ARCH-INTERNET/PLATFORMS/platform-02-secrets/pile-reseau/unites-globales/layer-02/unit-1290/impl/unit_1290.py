from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1290Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1290Result:
    if not key:
        raise ValueError("E_UNIT_1290_INVALID")
    if not value:
        raise ValueError("E_UNIT_1290_INVALID")
    return Unit1290Result(key=key, value=value)
