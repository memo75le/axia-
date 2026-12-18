from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0545Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0545Result:
    if not key:
        raise ValueError("E_UNIT_0545_INVALID")
    if not value:
        raise ValueError("E_UNIT_0545_INVALID")
    return Unit0545Result(key=key, value=value)
