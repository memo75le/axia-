from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0793Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0793Result:
    if not key:
        raise ValueError("E_UNIT_0793_INVALID")
    if not value:
        raise ValueError("E_UNIT_0793_INVALID")
    return Unit0793Result(key=key, value=value)
