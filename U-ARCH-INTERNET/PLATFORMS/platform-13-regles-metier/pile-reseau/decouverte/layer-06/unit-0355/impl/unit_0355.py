from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0355Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0355Result:
    if not key:
        raise ValueError("E_UNIT_0355_INVALID")
    if not value:
        raise ValueError("E_UNIT_0355_INVALID")
    return Unit0355Result(key=key, value=value)
