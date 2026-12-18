from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0220Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0220Result:
    if not key:
        raise ValueError("E_UNIT_0220_INVALID")
    if not value:
        raise ValueError("E_UNIT_0220_INVALID")
    return Unit0220Result(key=key, value=value)
