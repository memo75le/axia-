from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0466Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0466Result:
    if not key:
        raise ValueError("E_UNIT_0466_INVALID")
    if not value:
        raise ValueError("E_UNIT_0466_INVALID")
    return Unit0466Result(key=key, value=value)
