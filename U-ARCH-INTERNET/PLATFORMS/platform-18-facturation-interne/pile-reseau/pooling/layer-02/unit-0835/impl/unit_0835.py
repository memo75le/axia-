from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0835Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0835Result:
    if not key:
        raise ValueError("E_UNIT_0835_INVALID")
    if not value:
        raise ValueError("E_UNIT_0835_INVALID")
    return Unit0835Result(key=key, value=value)
