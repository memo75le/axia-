from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0050Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0050Result:
    if not key:
        raise ValueError("E_UNIT_0050_INVALID")
    if not value:
        raise ValueError("E_UNIT_0050_INVALID")
    return Unit0050Result(key=key, value=value)
