from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0486Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0486Result:
    if not key:
        raise ValueError("E_UNIT_0486_INVALID")
    if not value:
        raise ValueError("E_UNIT_0486_INVALID")
    return Unit0486Result(key=key, value=value)
