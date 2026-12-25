from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0873Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0873Result:
    if not key:
        raise ValueError("E_UNIT_0873_INVALID")
    if not value:
        raise ValueError("E_UNIT_0873_INVALID")
    return Unit0873Result(key=key, value=value)
