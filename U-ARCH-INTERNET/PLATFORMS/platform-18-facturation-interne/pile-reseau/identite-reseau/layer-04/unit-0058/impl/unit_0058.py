from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0058Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0058Result:
    if not key:
        raise ValueError("E_UNIT_0058_INVALID")
    if not value:
        raise ValueError("E_UNIT_0058_INVALID")
    return Unit0058Result(key=key, value=value)
