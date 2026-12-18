from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0758Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0758Result:
    if not key:
        raise ValueError("E_UNIT_0758_INVALID")
    if not value:
        raise ValueError("E_UNIT_0758_INVALID")
    return Unit0758Result(key=key, value=value)
