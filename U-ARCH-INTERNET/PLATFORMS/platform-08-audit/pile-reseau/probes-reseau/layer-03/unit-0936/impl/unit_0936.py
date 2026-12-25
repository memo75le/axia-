from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0936Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0936Result:
    if not key:
        raise ValueError("E_UNIT_0936_INVALID")
    if not value:
        raise ValueError("E_UNIT_0936_INVALID")
    return Unit0936Result(key=key, value=value)
