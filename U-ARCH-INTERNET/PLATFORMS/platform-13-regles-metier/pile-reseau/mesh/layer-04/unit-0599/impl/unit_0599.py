from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0599Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0599Result:
    if not key:
        raise ValueError("E_UNIT_0599_INVALID")
    if not value:
        raise ValueError("E_UNIT_0599_INVALID")
    return Unit0599Result(key=key, value=value)
