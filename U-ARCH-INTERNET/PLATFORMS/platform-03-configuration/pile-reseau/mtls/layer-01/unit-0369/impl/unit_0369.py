from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0369Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0369Result:
    if not key:
        raise ValueError("E_UNIT_0369_INVALID")
    if not value:
        raise ValueError("E_UNIT_0369_INVALID")
    return Unit0369Result(key=key, value=value)
