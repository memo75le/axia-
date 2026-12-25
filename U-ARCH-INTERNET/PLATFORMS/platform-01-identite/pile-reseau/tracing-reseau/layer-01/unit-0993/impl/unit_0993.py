from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0993Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0993Result:
    if not key:
        raise ValueError("E_UNIT_0993_INVALID")
    if not value:
        raise ValueError("E_UNIT_0993_INVALID")
    return Unit0993Result(key=key, value=value)
