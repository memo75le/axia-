from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0484Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0484Result:
    if not key:
        raise ValueError("E_UNIT_0484_INVALID")
    if not value:
        raise ValueError("E_UNIT_0484_INVALID")
    return Unit0484Result(key=key, value=value)
