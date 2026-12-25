from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0616Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0616Result:
    if not key:
        raise ValueError("E_UNIT_0616_INVALID")
    if not value:
        raise ValueError("E_UNIT_0616_INVALID")
    return Unit0616Result(key=key, value=value)
