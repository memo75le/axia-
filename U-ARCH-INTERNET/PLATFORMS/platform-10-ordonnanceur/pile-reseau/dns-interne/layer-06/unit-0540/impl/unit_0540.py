from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0540Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0540Result:
    if not key:
        raise ValueError("E_UNIT_0540_INVALID")
    if not value:
        raise ValueError("E_UNIT_0540_INVALID")
    return Unit0540Result(key=key, value=value)
