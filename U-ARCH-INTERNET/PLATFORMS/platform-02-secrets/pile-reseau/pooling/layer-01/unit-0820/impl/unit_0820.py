from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0820Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0820Result:
    if not key:
        raise ValueError("E_UNIT_0820_INVALID")
    if not value:
        raise ValueError("E_UNIT_0820_INVALID")
    return Unit0820Result(key=key, value=value)
