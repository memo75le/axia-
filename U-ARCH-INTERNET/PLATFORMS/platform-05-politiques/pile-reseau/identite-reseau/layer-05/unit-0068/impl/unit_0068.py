from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0068Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0068Result:
    if not key:
        raise ValueError("E_UNIT_0068_INVALID")
    if not value:
        raise ValueError("E_UNIT_0068_INVALID")
    return Unit0068Result(key=key, value=value)
