from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0243Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0243Result:
    if not key:
        raise ValueError("E_UNIT_0243_INVALID")
    if not value:
        raise ValueError("E_UNIT_0243_INVALID")
    return Unit0243Result(key=key, value=value)
