from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0074Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0074Result:
    if not key:
        raise ValueError("E_UNIT_0074_INVALID")
    if not value:
        raise ValueError("E_UNIT_0074_INVALID")
    return Unit0074Result(key=key, value=value)
