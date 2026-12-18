from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0855Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0855Result:
    if not key:
        raise ValueError("E_UNIT_0855_INVALID")
    if not value:
        raise ValueError("E_UNIT_0855_INVALID")
    return Unit0855Result(key=key, value=value)
