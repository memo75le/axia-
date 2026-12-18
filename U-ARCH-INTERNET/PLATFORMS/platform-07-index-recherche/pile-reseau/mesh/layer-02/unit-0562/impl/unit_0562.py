from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0562Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0562Result:
    if not key:
        raise ValueError("E_UNIT_0562_INVALID")
    if not value:
        raise ValueError("E_UNIT_0562_INVALID")
    return Unit0562Result(key=key, value=value)
