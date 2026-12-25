from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0636Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0636Result:
    if not key:
        raise ValueError("E_UNIT_0636_INVALID")
    if not value:
        raise ValueError("E_UNIT_0636_INVALID")
    return Unit0636Result(key=key, value=value)
