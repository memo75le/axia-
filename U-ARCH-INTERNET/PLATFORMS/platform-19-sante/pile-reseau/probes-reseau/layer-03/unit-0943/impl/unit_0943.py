from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0943Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0943Result:
    if not key:
        raise ValueError("E_UNIT_0943_INVALID")
    if not value:
        raise ValueError("E_UNIT_0943_INVALID")
    return Unit0943Result(key=key, value=value)
