from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0579Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0579Result:
    if not key:
        raise ValueError("E_UNIT_0579_INVALID")
    if not value:
        raise ValueError("E_UNIT_0579_INVALID")
    return Unit0579Result(key=key, value=value)
