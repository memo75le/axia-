from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0763Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0763Result:
    if not key:
        raise ValueError("E_UNIT_0763_INVALID")
    if not value:
        raise ValueError("E_UNIT_0763_INVALID")
    return Unit0763Result(key=key, value=value)
