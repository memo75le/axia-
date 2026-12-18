from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0603Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0603Result:
    if not key:
        raise ValueError("E_UNIT_0603_INVALID")
    if not value:
        raise ValueError("E_UNIT_0603_INVALID")
    return Unit0603Result(key=key, value=value)
