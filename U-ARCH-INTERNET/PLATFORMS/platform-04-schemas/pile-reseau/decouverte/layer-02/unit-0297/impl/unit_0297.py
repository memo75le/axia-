from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0297Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0297Result:
    if not key:
        raise ValueError("E_UNIT_0297_INVALID")
    if not value:
        raise ValueError("E_UNIT_0297_INVALID")
    return Unit0297Result(key=key, value=value)
