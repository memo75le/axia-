from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0456Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0456Result:
    if not key:
        raise ValueError("E_UNIT_0456_INVALID")
    if not value:
        raise ValueError("E_UNIT_0456_INVALID")
    return Unit0456Result(key=key, value=value)
