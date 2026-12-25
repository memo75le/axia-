from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0783Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0783Result:
    if not key:
        raise ValueError("E_UNIT_0783_INVALID")
    if not value:
        raise ValueError("E_UNIT_0783_INVALID")
    return Unit0783Result(key=key, value=value)
