from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0885Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0885Result:
    if not key:
        raise ValueError("E_UNIT_0885_INVALID")
    if not value:
        raise ValueError("E_UNIT_0885_INVALID")
    return Unit0885Result(key=key, value=value)
