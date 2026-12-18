from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0674Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0674Result:
    if not key:
        raise ValueError("E_UNIT_0674_INVALID")
    if not value:
        raise ValueError("E_UNIT_0674_INVALID")
    return Unit0674Result(key=key, value=value)
