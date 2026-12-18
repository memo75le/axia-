from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0774Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0774Result:
    if not key:
        raise ValueError("E_UNIT_0774_INVALID")
    if not value:
        raise ValueError("E_UNIT_0774_INVALID")
    return Unit0774Result(key=key, value=value)
