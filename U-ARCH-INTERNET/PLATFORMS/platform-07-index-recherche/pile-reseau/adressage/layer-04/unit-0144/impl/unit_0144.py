from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0144Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0144Result:
    if not key:
        raise ValueError("E_UNIT_0144_INVALID")
    if not value:
        raise ValueError("E_UNIT_0144_INVALID")
    return Unit0144Result(key=key, value=value)
