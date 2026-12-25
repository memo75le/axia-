from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0753Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0753Result:
    if not key:
        raise ValueError("E_UNIT_0753_INVALID")
    if not value:
        raise ValueError("E_UNIT_0753_INVALID")
    return Unit0753Result(key=key, value=value)
