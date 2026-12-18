from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0122Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0122Result:
    if not key:
        raise ValueError("E_UNIT_0122_INVALID")
    if not value:
        raise ValueError("E_UNIT_0122_INVALID")
    return Unit0122Result(key=key, value=value)
