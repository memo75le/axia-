from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0305Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0305Result:
    if not key:
        raise ValueError("E_UNIT_0305_INVALID")
    if not value:
        raise ValueError("E_UNIT_0305_INVALID")
    return Unit0305Result(key=key, value=value)
