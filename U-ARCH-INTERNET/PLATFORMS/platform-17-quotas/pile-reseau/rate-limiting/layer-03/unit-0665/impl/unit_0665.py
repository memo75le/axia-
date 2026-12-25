from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0665Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0665Result:
    if not key:
        raise ValueError("E_UNIT_0665_INVALID")
    if not value:
        raise ValueError("E_UNIT_0665_INVALID")
    return Unit0665Result(key=key, value=value)
