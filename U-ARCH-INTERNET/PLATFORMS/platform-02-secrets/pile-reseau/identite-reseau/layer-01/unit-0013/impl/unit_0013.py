from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0013Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0013Result:
    if not key:
        raise ValueError("E_UNIT_0013_INVALID")
    if not value:
        raise ValueError("E_UNIT_0013_INVALID")
    return Unit0013Result(key=key, value=value)
