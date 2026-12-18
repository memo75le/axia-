from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0829Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0829Result:
    if not key:
        raise ValueError("E_UNIT_0829_INVALID")
    if not value:
        raise ValueError("E_UNIT_0829_INVALID")
    return Unit0829Result(key=key, value=value)
