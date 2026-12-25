from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0280Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0280Result:
    if not key:
        raise ValueError("E_UNIT_0280_INVALID")
    if not value:
        raise ValueError("E_UNIT_0280_INVALID")
    return Unit0280Result(key=key, value=value)
