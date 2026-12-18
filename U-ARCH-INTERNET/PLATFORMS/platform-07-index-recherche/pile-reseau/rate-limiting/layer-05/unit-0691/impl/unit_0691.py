from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0691Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0691Result:
    if not key:
        raise ValueError("E_UNIT_0691_INVALID")
    if not value:
        raise ValueError("E_UNIT_0691_INVALID")
    return Unit0691Result(key=key, value=value)
