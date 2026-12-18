from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0596Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0596Result:
    if not key:
        raise ValueError("E_UNIT_0596_INVALID")
    if not value:
        raise ValueError("E_UNIT_0596_INVALID")
    return Unit0596Result(key=key, value=value)
