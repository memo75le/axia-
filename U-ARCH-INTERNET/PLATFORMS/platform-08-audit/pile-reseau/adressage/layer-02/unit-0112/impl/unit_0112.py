from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0112Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0112Result:
    if not key:
        raise ValueError("E_UNIT_0112_INVALID")
    if not value:
        raise ValueError("E_UNIT_0112_INVALID")
    return Unit0112Result(key=key, value=value)
