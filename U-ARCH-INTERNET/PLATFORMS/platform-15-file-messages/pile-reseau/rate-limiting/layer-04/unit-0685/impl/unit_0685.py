from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0685Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0685Result:
    if not key:
        raise ValueError("E_UNIT_0685_INVALID")
    if not value:
        raise ValueError("E_UNIT_0685_INVALID")
    return Unit0685Result(key=key, value=value)
