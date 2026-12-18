from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0277Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0277Result:
    if not key:
        raise ValueError("E_UNIT_0277_INVALID")
    if not value:
        raise ValueError("E_UNIT_0277_INVALID")
    return Unit0277Result(key=key, value=value)
