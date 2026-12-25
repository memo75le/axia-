from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0075Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0075Result:
    if not key:
        raise ValueError("E_UNIT_0075_INVALID")
    if not value:
        raise ValueError("E_UNIT_0075_INVALID")
    return Unit0075Result(key=key, value=value)
