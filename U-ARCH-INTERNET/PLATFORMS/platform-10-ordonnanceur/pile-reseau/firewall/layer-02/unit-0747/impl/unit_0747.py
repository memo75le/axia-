from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0747Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0747Result:
    if not key:
        raise ValueError("E_UNIT_0747_INVALID")
    if not value:
        raise ValueError("E_UNIT_0747_INVALID")
    return Unit0747Result(key=key, value=value)
