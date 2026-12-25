from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0902Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0902Result:
    if not key:
        raise ValueError("E_UNIT_0902_INVALID")
    if not value:
        raise ValueError("E_UNIT_0902_INVALID")
    return Unit0902Result(key=key, value=value)
