from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0416Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0416Result:
    if not key:
        raise ValueError("E_UNIT_0416_INVALID")
    if not value:
        raise ValueError("E_UNIT_0416_INVALID")
    return Unit0416Result(key=key, value=value)
