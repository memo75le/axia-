from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0033Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0033Result:
    if not key:
        raise ValueError("E_UNIT_0033_INVALID")
    if not value:
        raise ValueError("E_UNIT_0033_INVALID")
    return Unit0033Result(key=key, value=value)
