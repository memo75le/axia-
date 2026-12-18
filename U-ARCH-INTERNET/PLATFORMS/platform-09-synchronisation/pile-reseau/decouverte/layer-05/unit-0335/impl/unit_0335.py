from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0335Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0335Result:
    if not key:
        raise ValueError("E_UNIT_0335_INVALID")
    if not value:
        raise ValueError("E_UNIT_0335_INVALID")
    return Unit0335Result(key=key, value=value)
