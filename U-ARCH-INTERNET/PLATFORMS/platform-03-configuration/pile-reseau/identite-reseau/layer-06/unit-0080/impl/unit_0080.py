from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0080Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0080Result:
    if not key:
        raise ValueError("E_UNIT_0080_INVALID")
    if not value:
        raise ValueError("E_UNIT_0080_INVALID")
    return Unit0080Result(key=key, value=value)
