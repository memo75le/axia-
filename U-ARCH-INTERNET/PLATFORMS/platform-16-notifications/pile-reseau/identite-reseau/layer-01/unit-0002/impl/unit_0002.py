from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0002Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0002Result:
    if not key:
        raise ValueError("E_UNIT_0002_INVALID")
    if not value:
        raise ValueError("E_UNIT_0002_INVALID")
    return Unit0002Result(key=key, value=value)
