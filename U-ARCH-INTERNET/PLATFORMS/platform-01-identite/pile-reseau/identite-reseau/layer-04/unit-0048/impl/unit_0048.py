from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0048Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0048Result:
    if not key:
        raise ValueError("E_UNIT_0048_INVALID")
    if not value:
        raise ValueError("E_UNIT_0048_INVALID")
    return Unit0048Result(key=key, value=value)
