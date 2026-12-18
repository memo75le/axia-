from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0086Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0086Result:
    if not key:
        raise ValueError("E_UNIT_0086_INVALID")
    if not value:
        raise ValueError("E_UNIT_0086_INVALID")
    return Unit0086Result(key=key, value=value)
