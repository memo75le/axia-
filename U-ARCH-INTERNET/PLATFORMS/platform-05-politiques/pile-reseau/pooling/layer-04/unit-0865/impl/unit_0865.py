from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0865Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0865Result:
    if not key:
        raise ValueError("E_UNIT_0865_INVALID")
    if not value:
        raise ValueError("E_UNIT_0865_INVALID")
    return Unit0865Result(key=key, value=value)
