from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0517Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0517Result:
    if not key:
        raise ValueError("E_UNIT_0517_INVALID")
    if not value:
        raise ValueError("E_UNIT_0517_INVALID")
    return Unit0517Result(key=key, value=value)
