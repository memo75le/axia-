from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0235Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0235Result:
    if not key:
        raise ValueError("E_UNIT_0235_INVALID")
    if not value:
        raise ValueError("E_UNIT_0235_INVALID")
    return Unit0235Result(key=key, value=value)
