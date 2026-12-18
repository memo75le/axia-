from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0949Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0949Result:
    if not key:
        raise ValueError("E_UNIT_0949_INVALID")
    if not value:
        raise ValueError("E_UNIT_0949_INVALID")
    return Unit0949Result(key=key, value=value)
