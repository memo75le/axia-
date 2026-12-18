from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0671Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0671Result:
    if not key:
        raise ValueError("E_UNIT_0671_INVALID")
    if not value:
        raise ValueError("E_UNIT_0671_INVALID")
    return Unit0671Result(key=key, value=value)
