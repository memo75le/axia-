from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0707Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0707Result:
    if not key:
        raise ValueError("E_UNIT_0707_INVALID")
    if not value:
        raise ValueError("E_UNIT_0707_INVALID")
    return Unit0707Result(key=key, value=value)
