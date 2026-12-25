from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0518Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0518Result:
    if not key:
        raise ValueError("E_UNIT_0518_INVALID")
    if not value:
        raise ValueError("E_UNIT_0518_INVALID")
    return Unit0518Result(key=key, value=value)
