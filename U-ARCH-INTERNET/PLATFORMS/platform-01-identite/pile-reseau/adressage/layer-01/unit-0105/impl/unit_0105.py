from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0105Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0105Result:
    if not key:
        raise ValueError("E_UNIT_0105_INVALID")
    if not value:
        raise ValueError("E_UNIT_0105_INVALID")
    return Unit0105Result(key=key, value=value)
