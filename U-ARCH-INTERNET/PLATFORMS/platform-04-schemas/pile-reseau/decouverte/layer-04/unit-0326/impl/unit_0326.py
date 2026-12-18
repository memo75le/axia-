from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0326Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0326Result:
    if not key:
        raise ValueError("E_UNIT_0326_INVALID")
    if not value:
        raise ValueError("E_UNIT_0326_INVALID")
    return Unit0326Result(key=key, value=value)
