from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0372Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0372Result:
    if not key:
        raise ValueError("E_UNIT_0372_INVALID")
    if not value:
        raise ValueError("E_UNIT_0372_INVALID")
    return Unit0372Result(key=key, value=value)
