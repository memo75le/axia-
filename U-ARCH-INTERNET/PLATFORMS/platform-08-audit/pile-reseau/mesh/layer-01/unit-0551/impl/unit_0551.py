from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0551Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0551Result:
    if not key:
        raise ValueError("E_UNIT_0551_INVALID")
    if not value:
        raise ValueError("E_UNIT_0551_INVALID")
    return Unit0551Result(key=key, value=value)
