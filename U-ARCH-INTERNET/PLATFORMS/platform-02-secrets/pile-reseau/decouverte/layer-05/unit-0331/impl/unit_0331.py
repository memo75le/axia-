from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0331Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0331Result:
    if not key:
        raise ValueError("E_UNIT_0331_INVALID")
    if not value:
        raise ValueError("E_UNIT_0331_INVALID")
    return Unit0331Result(key=key, value=value)
