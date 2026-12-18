from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0176Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0176Result:
    if not key:
        raise ValueError("E_UNIT_0176_INVALID")
    if not value:
        raise ValueError("E_UNIT_0176_INVALID")
    return Unit0176Result(key=key, value=value)
