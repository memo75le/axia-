from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0240Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0240Result:
    if not key:
        raise ValueError("E_UNIT_0240_INVALID")
    if not value:
        raise ValueError("E_UNIT_0240_INVALID")
    return Unit0240Result(key=key, value=value)
