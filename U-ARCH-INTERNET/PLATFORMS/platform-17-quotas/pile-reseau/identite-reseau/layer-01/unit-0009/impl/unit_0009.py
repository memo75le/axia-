from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0009Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0009Result:
    if not key:
        raise ValueError("E_UNIT_0009_INVALID")
    if not value:
        raise ValueError("E_UNIT_0009_INVALID")
    return Unit0009Result(key=key, value=value)
