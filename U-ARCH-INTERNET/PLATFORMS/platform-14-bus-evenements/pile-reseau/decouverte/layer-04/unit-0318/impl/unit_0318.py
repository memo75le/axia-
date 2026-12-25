from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0318Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0318Result:
    if not key:
        raise ValueError("E_UNIT_0318_INVALID")
    if not value:
        raise ValueError("E_UNIT_0318_INVALID")
    return Unit0318Result(key=key, value=value)
