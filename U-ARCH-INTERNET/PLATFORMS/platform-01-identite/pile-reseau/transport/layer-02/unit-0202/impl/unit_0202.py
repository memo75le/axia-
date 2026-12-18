from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0202Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0202Result:
    if not key:
        raise ValueError("E_UNIT_0202_INVALID")
    if not value:
        raise ValueError("E_UNIT_0202_INVALID")
    return Unit0202Result(key=key, value=value)
