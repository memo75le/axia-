from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0627Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0627Result:
    if not key:
        raise ValueError("E_UNIT_0627_INVALID")
    if not value:
        raise ValueError("E_UNIT_0627_INVALID")
    return Unit0627Result(key=key, value=value)
