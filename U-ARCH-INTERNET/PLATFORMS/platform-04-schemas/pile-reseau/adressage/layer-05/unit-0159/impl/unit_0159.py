from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0159Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0159Result:
    if not key:
        raise ValueError("E_UNIT_0159_INVALID")
    if not value:
        raise ValueError("E_UNIT_0159_INVALID")
    return Unit0159Result(key=key, value=value)
