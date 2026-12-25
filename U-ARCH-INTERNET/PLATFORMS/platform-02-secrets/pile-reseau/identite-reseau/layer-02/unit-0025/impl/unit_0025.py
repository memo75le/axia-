from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0025Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0025Result:
    if not key:
        raise ValueError("E_UNIT_0025_INVALID")
    if not value:
        raise ValueError("E_UNIT_0025_INVALID")
    return Unit0025Result(key=key, value=value)
