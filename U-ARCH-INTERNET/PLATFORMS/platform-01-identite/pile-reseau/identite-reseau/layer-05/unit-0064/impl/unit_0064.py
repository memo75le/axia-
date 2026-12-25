from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0064Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0064Result:
    if not key:
        raise ValueError("E_UNIT_0064_INVALID")
    if not value:
        raise ValueError("E_UNIT_0064_INVALID")
    return Unit0064Result(key=key, value=value)
