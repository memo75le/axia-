from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0115Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0115Result:
    if not key:
        raise ValueError("E_UNIT_0115_INVALID")
    if not value:
        raise ValueError("E_UNIT_0115_INVALID")
    return Unit0115Result(key=key, value=value)
