from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0111Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0111Result:
    if not key:
        raise ValueError("E_UNIT_0111_INVALID")
    if not value:
        raise ValueError("E_UNIT_0111_INVALID")
    return Unit0111Result(key=key, value=value)
