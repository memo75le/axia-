from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0304Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0304Result:
    if not key:
        raise ValueError("E_UNIT_0304_INVALID")
    if not value:
        raise ValueError("E_UNIT_0304_INVALID")
    return Unit0304Result(key=key, value=value)
