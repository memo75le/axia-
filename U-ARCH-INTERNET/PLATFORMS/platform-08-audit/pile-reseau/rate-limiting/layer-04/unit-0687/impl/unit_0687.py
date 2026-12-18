from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0687Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0687Result:
    if not key:
        raise ValueError("E_UNIT_0687_INVALID")
    if not value:
        raise ValueError("E_UNIT_0687_INVALID")
    return Unit0687Result(key=key, value=value)
