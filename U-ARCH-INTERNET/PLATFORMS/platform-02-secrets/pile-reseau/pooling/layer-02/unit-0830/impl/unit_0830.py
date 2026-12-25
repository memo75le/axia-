from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0830Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0830Result:
    if not key:
        raise ValueError("E_UNIT_0830_INVALID")
    if not value:
        raise ValueError("E_UNIT_0830_INVALID")
    return Unit0830Result(key=key, value=value)
