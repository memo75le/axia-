from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0978Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0978Result:
    if not key:
        raise ValueError("E_UNIT_0978_INVALID")
    if not value:
        raise ValueError("E_UNIT_0978_INVALID")
    return Unit0978Result(key=key, value=value)
