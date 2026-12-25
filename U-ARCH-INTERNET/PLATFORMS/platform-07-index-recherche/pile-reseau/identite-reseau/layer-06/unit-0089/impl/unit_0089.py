from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0089Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0089Result:
    if not key:
        raise ValueError("E_UNIT_0089_INVALID")
    if not value:
        raise ValueError("E_UNIT_0089_INVALID")
    return Unit0089Result(key=key, value=value)
