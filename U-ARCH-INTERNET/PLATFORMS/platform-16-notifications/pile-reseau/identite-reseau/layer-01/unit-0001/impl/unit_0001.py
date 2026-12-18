from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0001Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0001Result:
    if not key:
        raise ValueError("E_UNIT_0001_INVALID")
    if not value:
        raise ValueError("E_UNIT_0001_INVALID")
    return Unit0001Result(key=key, value=value)
