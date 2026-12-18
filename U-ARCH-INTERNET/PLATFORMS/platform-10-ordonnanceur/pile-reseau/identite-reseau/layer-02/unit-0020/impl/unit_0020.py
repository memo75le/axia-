from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0020Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0020Result:
    if not key:
        raise ValueError("E_UNIT_0020_INVALID")
    if not value:
        raise ValueError("E_UNIT_0020_INVALID")
    return Unit0020Result(key=key, value=value)
