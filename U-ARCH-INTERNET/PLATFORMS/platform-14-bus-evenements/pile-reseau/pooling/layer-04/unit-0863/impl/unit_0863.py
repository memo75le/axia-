from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0863Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0863Result:
    if not key:
        raise ValueError("E_UNIT_0863_INVALID")
    if not value:
        raise ValueError("E_UNIT_0863_INVALID")
    return Unit0863Result(key=key, value=value)
