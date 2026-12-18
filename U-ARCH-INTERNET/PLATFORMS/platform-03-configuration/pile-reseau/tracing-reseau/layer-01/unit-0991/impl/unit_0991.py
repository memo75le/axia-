from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0991Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0991Result:
    if not key:
        raise ValueError("E_UNIT_0991_INVALID")
    if not value:
        raise ValueError("E_UNIT_0991_INVALID")
    return Unit0991Result(key=key, value=value)
