from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0535Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0535Result:
    if not key:
        raise ValueError("E_UNIT_0535_INVALID")
    if not value:
        raise ValueError("E_UNIT_0535_INVALID")
    return Unit0535Result(key=key, value=value)
