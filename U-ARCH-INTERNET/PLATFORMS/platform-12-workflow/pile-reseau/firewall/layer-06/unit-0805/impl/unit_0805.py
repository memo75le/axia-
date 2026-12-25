from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0805Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0805Result:
    if not key:
        raise ValueError("E_UNIT_0805_INVALID")
    if not value:
        raise ValueError("E_UNIT_0805_INVALID")
    return Unit0805Result(key=key, value=value)
