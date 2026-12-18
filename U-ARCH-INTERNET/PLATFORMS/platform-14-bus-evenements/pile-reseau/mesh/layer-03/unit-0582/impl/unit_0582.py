from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0582Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0582Result:
    if not key:
        raise ValueError("E_UNIT_0582_INVALID")
    if not value:
        raise ValueError("E_UNIT_0582_INVALID")
    return Unit0582Result(key=key, value=value)
