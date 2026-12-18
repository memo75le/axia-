from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0230Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0230Result:
    if not key:
        raise ValueError("E_UNIT_0230_INVALID")
    if not value:
        raise ValueError("E_UNIT_0230_INVALID")
    return Unit0230Result(key=key, value=value)
