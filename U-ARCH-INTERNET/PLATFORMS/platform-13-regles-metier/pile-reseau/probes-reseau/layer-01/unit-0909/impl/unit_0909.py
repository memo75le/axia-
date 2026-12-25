from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0909Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0909Result:
    if not key:
        raise ValueError("E_UNIT_0909_INVALID")
    if not value:
        raise ValueError("E_UNIT_0909_INVALID")
    return Unit0909Result(key=key, value=value)
