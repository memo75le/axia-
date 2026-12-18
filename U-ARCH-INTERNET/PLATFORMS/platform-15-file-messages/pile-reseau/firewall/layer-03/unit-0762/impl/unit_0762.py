from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0762Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0762Result:
    if not key:
        raise ValueError("E_UNIT_0762_INVALID")
    if not value:
        raise ValueError("E_UNIT_0762_INVALID")
    return Unit0762Result(key=key, value=value)
