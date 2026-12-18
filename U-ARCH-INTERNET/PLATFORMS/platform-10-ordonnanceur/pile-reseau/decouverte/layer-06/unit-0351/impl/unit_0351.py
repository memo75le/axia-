from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0351Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0351Result:
    if not key:
        raise ValueError("E_UNIT_0351_INVALID")
    if not value:
        raise ValueError("E_UNIT_0351_INVALID")
    return Unit0351Result(key=key, value=value)
