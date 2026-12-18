from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0242Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0242Result:
    if not key:
        raise ValueError("E_UNIT_0242_INVALID")
    if not value:
        raise ValueError("E_UNIT_0242_INVALID")
    return Unit0242Result(key=key, value=value)
