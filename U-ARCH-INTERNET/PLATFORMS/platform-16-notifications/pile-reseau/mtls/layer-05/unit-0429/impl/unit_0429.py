from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0429Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0429Result:
    if not key:
        raise ValueError("E_UNIT_0429_INVALID")
    if not value:
        raise ValueError("E_UNIT_0429_INVALID")
    return Unit0429Result(key=key, value=value)
