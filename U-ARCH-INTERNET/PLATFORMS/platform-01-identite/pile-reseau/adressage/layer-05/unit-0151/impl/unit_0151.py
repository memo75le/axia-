from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0151Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0151Result:
    if not key:
        raise ValueError("E_UNIT_0151_INVALID")
    if not value:
        raise ValueError("E_UNIT_0151_INVALID")
    return Unit0151Result(key=key, value=value)
