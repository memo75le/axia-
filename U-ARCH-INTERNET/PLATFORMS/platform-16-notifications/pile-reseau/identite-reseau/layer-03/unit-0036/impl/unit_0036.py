from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0036Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0036Result:
    if not key:
        raise ValueError("E_UNIT_0036_INVALID")
    if not value:
        raise ValueError("E_UNIT_0036_INVALID")
    return Unit0036Result(key=key, value=value)
