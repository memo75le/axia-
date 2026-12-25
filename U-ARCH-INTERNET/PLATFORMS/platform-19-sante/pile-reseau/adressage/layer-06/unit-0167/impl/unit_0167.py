from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0167Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0167Result:
    if not key:
        raise ValueError("E_UNIT_0167_INVALID")
    if not value:
        raise ValueError("E_UNIT_0167_INVALID")
    return Unit0167Result(key=key, value=value)
