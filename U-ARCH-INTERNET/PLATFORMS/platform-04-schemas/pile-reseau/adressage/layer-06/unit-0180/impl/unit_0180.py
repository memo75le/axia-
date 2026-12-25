from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0180Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0180Result:
    if not key:
        raise ValueError("E_UNIT_0180_INVALID")
    if not value:
        raise ValueError("E_UNIT_0180_INVALID")
    return Unit0180Result(key=key, value=value)
