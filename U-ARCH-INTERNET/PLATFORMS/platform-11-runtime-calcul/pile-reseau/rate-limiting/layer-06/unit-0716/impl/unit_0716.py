from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0716Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0716Result:
    if not key:
        raise ValueError("E_UNIT_0716_INVALID")
    if not value:
        raise ValueError("E_UNIT_0716_INVALID")
    return Unit0716Result(key=key, value=value)
