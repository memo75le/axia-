from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0695Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0695Result:
    if not key:
        raise ValueError("E_UNIT_0695_INVALID")
    if not value:
        raise ValueError("E_UNIT_0695_INVALID")
    return Unit0695Result(key=key, value=value)
