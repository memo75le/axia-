from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0219Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0219Result:
    if not key:
        raise ValueError("E_UNIT_0219_INVALID")
    if not value:
        raise ValueError("E_UNIT_0219_INVALID")
    return Unit0219Result(key=key, value=value)
