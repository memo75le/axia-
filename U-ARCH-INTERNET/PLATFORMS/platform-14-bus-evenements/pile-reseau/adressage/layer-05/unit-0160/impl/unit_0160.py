from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0160Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0160Result:
    if not key:
        raise ValueError("E_UNIT_0160_INVALID")
    if not value:
        raise ValueError("E_UNIT_0160_INVALID")
    return Unit0160Result(key=key, value=value)
