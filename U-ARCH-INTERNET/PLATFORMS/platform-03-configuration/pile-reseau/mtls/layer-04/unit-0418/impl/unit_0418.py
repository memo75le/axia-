from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0418Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0418Result:
    if not key:
        raise ValueError("E_UNIT_0418_INVALID")
    if not value:
        raise ValueError("E_UNIT_0418_INVALID")
    return Unit0418Result(key=key, value=value)
