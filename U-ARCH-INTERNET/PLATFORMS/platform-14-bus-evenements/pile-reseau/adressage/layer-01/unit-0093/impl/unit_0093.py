from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0093Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0093Result:
    if not key:
        raise ValueError("E_UNIT_0093_INVALID")
    if not value:
        raise ValueError("E_UNIT_0093_INVALID")
    return Unit0093Result(key=key, value=value)
