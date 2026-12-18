from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0204Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0204Result:
    if not key:
        raise ValueError("E_UNIT_0204_INVALID")
    if not value:
        raise ValueError("E_UNIT_0204_INVALID")
    return Unit0204Result(key=key, value=value)
