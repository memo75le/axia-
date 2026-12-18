from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0647Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0647Result:
    if not key:
        raise ValueError("E_UNIT_0647_INVALID")
    if not value:
        raise ValueError("E_UNIT_0647_INVALID")
    return Unit0647Result(key=key, value=value)
