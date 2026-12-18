from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0023Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0023Result:
    if not key:
        raise ValueError("E_UNIT_0023_INVALID")
    if not value:
        raise ValueError("E_UNIT_0023_INVALID")
    return Unit0023Result(key=key, value=value)
