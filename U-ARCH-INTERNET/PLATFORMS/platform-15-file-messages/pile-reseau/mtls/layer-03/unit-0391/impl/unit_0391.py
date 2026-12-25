from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0391Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0391Result:
    if not key:
        raise ValueError("E_UNIT_0391_INVALID")
    if not value:
        raise ValueError("E_UNIT_0391_INVALID")
    return Unit0391Result(key=key, value=value)
