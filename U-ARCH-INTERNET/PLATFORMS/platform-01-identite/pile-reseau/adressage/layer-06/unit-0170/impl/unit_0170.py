from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0170Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0170Result:
    if not key:
        raise ValueError("E_UNIT_0170_INVALID")
    if not value:
        raise ValueError("E_UNIT_0170_INVALID")
    return Unit0170Result(key=key, value=value)
