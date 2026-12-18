from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0360Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0360Result:
    if not key:
        raise ValueError("E_UNIT_0360_INVALID")
    if not value:
        raise ValueError("E_UNIT_0360_INVALID")
    return Unit0360Result(key=key, value=value)
