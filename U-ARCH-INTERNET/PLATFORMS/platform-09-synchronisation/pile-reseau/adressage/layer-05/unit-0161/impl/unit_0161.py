from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0161Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0161Result:
    if not key:
        raise ValueError("E_UNIT_0161_INVALID")
    if not value:
        raise ValueError("E_UNIT_0161_INVALID")
    return Unit0161Result(key=key, value=value)
