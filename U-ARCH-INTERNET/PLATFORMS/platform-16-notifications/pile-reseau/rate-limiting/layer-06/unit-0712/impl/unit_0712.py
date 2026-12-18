from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0712Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0712Result:
    if not key:
        raise ValueError("E_UNIT_0712_INVALID")
    if not value:
        raise ValueError("E_UNIT_0712_INVALID")
    return Unit0712Result(key=key, value=value)
