from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0191Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0191Result:
    if not key:
        raise ValueError("E_UNIT_0191_INVALID")
    if not value:
        raise ValueError("E_UNIT_0191_INVALID")
    return Unit0191Result(key=key, value=value)
