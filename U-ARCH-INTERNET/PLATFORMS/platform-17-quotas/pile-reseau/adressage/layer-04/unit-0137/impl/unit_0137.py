from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0137Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0137Result:
    if not key:
        raise ValueError("E_UNIT_0137_INVALID")
    if not value:
        raise ValueError("E_UNIT_0137_INVALID")
    return Unit0137Result(key=key, value=value)
