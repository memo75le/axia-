from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0861Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0861Result:
    if not key:
        raise ValueError("E_UNIT_0861_INVALID")
    if not value:
        raise ValueError("E_UNIT_0861_INVALID")
    return Unit0861Result(key=key, value=value)
