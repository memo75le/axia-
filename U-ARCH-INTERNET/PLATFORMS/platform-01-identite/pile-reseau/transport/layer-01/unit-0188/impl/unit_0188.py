from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0188Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0188Result:
    if not key:
        raise ValueError("E_UNIT_0188_INVALID")
    if not value:
        raise ValueError("E_UNIT_0188_INVALID")
    return Unit0188Result(key=key, value=value)
