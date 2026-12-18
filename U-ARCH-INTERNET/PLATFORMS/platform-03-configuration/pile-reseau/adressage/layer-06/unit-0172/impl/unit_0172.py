from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0172Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0172Result:
    if not key:
        raise ValueError("E_UNIT_0172_INVALID")
    if not value:
        raise ValueError("E_UNIT_0172_INVALID")
    return Unit0172Result(key=key, value=value)
