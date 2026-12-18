from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0591Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0591Result:
    if not key:
        raise ValueError("E_UNIT_0591_INVALID")
    if not value:
        raise ValueError("E_UNIT_0591_INVALID")
    return Unit0591Result(key=key, value=value)
