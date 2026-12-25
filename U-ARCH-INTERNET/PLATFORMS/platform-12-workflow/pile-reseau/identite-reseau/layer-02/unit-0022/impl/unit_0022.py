from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0022Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0022Result:
    if not key:
        raise ValueError("E_UNIT_0022_INVALID")
    if not value:
        raise ValueError("E_UNIT_0022_INVALID")
    return Unit0022Result(key=key, value=value)
