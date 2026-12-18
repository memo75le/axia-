from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0146Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0146Result:
    if not key:
        raise ValueError("E_UNIT_0146_INVALID")
    if not value:
        raise ValueError("E_UNIT_0146_INVALID")
    return Unit0146Result(key=key, value=value)
