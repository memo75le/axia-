from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0661Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0661Result:
    if not key:
        raise ValueError("E_UNIT_0661_INVALID")
    if not value:
        raise ValueError("E_UNIT_0661_INVALID")
    return Unit0661Result(key=key, value=value)
