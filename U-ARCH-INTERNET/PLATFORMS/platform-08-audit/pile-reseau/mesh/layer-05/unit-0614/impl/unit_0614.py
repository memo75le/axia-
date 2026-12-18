from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0614Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0614Result:
    if not key:
        raise ValueError("E_UNIT_0614_INVALID")
    if not value:
        raise ValueError("E_UNIT_0614_INVALID")
    return Unit0614Result(key=key, value=value)
