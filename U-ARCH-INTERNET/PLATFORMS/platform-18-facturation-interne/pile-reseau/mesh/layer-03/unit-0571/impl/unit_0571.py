from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0571Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0571Result:
    if not key:
        raise ValueError("E_UNIT_0571_INVALID")
    if not value:
        raise ValueError("E_UNIT_0571_INVALID")
    return Unit0571Result(key=key, value=value)
