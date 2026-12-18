from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0862Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0862Result:
    if not key:
        raise ValueError("E_UNIT_0862_INVALID")
    if not value:
        raise ValueError("E_UNIT_0862_INVALID")
    return Unit0862Result(key=key, value=value)
