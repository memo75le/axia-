from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0223Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0223Result:
    if not key:
        raise ValueError("E_UNIT_0223_INVALID")
    if not value:
        raise ValueError("E_UNIT_0223_INVALID")
    return Unit0223Result(key=key, value=value)
