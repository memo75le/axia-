from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0772Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0772Result:
    if not key:
        raise ValueError("E_UNIT_0772_INVALID")
    if not value:
        raise ValueError("E_UNIT_0772_INVALID")
    return Unit0772Result(key=key, value=value)
