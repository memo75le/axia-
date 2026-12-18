from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0519Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0519Result:
    if not key:
        raise ValueError("E_UNIT_0519_INVALID")
    if not value:
        raise ValueError("E_UNIT_0519_INVALID")
    return Unit0519Result(key=key, value=value)
