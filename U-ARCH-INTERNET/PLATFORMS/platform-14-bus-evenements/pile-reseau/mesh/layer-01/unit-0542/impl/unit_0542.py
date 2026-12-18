from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0542Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0542Result:
    if not key:
        raise ValueError("E_UNIT_0542_INVALID")
    if not value:
        raise ValueError("E_UNIT_0542_INVALID")
    return Unit0542Result(key=key, value=value)
