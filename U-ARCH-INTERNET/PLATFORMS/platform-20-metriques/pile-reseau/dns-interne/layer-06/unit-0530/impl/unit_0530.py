from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0530Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0530Result:
    if not key:
        raise ValueError("E_UNIT_0530_INVALID")
    if not value:
        raise ValueError("E_UNIT_0530_INVALID")
    return Unit0530Result(key=key, value=value)
