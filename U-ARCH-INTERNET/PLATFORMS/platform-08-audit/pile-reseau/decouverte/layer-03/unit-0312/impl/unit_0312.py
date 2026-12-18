from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0312Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0312Result:
    if not key:
        raise ValueError("E_UNIT_0312_INVALID")
    if not value:
        raise ValueError("E_UNIT_0312_INVALID")
    return Unit0312Result(key=key, value=value)
