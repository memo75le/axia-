from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0165Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0165Result:
    if not key:
        raise ValueError("E_UNIT_0165_INVALID")
    if not value:
        raise ValueError("E_UNIT_0165_INVALID")
    return Unit0165Result(key=key, value=value)
