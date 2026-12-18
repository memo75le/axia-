from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0024Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0024Result:
    if not key:
        raise ValueError("E_UNIT_0024_INVALID")
    if not value:
        raise ValueError("E_UNIT_0024_INVALID")
    return Unit0024Result(key=key, value=value)
