from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0705Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0705Result:
    if not key:
        raise ValueError("E_UNIT_0705_INVALID")
    if not value:
        raise ValueError("E_UNIT_0705_INVALID")
    return Unit0705Result(key=key, value=value)
