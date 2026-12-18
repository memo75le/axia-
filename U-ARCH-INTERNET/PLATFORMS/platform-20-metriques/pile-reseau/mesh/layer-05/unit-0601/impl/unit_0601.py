from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0601Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0601Result:
    if not key:
        raise ValueError("E_UNIT_0601_INVALID")
    if not value:
        raise ValueError("E_UNIT_0601_INVALID")
    return Unit0601Result(key=key, value=value)
