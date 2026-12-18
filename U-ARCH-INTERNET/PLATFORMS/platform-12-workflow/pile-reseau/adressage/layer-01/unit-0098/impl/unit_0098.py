from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0098Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0098Result:
    if not key:
        raise ValueError("E_UNIT_0098_INVALID")
    if not value:
        raise ValueError("E_UNIT_0098_INVALID")
    return Unit0098Result(key=key, value=value)
