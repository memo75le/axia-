from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0121Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0121Result:
    if not key:
        raise ValueError("E_UNIT_0121_INVALID")
    if not value:
        raise ValueError("E_UNIT_0121_INVALID")
    return Unit0121Result(key=key, value=value)
