from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0610Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0610Result:
    if not key:
        raise ValueError("E_UNIT_0610_INVALID")
    if not value:
        raise ValueError("E_UNIT_0610_INVALID")
    return Unit0610Result(key=key, value=value)
