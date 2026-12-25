from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0267Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0267Result:
    if not key:
        raise ValueError("E_UNIT_0267_INVALID")
    if not value:
        raise ValueError("E_UNIT_0267_INVALID")
    return Unit0267Result(key=key, value=value)
