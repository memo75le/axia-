from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0163Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0163Result:
    if not key:
        raise ValueError("E_UNIT_0163_INVALID")
    if not value:
        raise ValueError("E_UNIT_0163_INVALID")
    return Unit0163Result(key=key, value=value)
