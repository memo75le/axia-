from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0525Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0525Result:
    if not key:
        raise ValueError("E_UNIT_0525_INVALID")
    if not value:
        raise ValueError("E_UNIT_0525_INVALID")
    return Unit0525Result(key=key, value=value)
