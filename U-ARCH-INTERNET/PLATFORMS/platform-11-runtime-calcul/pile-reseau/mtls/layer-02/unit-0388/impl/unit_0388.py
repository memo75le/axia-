from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0388Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0388Result:
    if not key:
        raise ValueError("E_UNIT_0388_INVALID")
    if not value:
        raise ValueError("E_UNIT_0388_INVALID")
    return Unit0388Result(key=key, value=value)
