from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0228Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0228Result:
    if not key:
        raise ValueError("E_UNIT_0228_INVALID")
    if not value:
        raise ValueError("E_UNIT_0228_INVALID")
    return Unit0228Result(key=key, value=value)
