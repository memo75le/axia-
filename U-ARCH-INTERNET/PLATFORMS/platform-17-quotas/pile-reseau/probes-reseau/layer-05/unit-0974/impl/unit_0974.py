from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0974Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0974Result:
    if not key:
        raise ValueError("E_UNIT_0974_INVALID")
    if not value:
        raise ValueError("E_UNIT_0974_INVALID")
    return Unit0974Result(key=key, value=value)
