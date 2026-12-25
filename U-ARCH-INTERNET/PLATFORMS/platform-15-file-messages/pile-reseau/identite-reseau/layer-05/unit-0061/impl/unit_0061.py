from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0061Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0061Result:
    if not key:
        raise ValueError("E_UNIT_0061_INVALID")
    if not value:
        raise ValueError("E_UNIT_0061_INVALID")
    return Unit0061Result(key=key, value=value)
