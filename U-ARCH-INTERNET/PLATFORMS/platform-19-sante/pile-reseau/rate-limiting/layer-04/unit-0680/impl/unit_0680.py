from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0680Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0680Result:
    if not key:
        raise ValueError("E_UNIT_0680_INVALID")
    if not value:
        raise ValueError("E_UNIT_0680_INVALID")
    return Unit0680Result(key=key, value=value)
