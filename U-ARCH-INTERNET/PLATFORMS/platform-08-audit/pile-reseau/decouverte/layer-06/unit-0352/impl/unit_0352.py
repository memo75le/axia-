from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0352Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0352Result:
    if not key:
        raise ValueError("E_UNIT_0352_INVALID")
    if not value:
        raise ValueError("E_UNIT_0352_INVALID")
    return Unit0352Result(key=key, value=value)
