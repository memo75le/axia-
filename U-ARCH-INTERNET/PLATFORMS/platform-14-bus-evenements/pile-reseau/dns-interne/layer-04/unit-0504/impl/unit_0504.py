from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0504Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0504Result:
    if not key:
        raise ValueError("E_UNIT_0504_INVALID")
    if not value:
        raise ValueError("E_UNIT_0504_INVALID")
    return Unit0504Result(key=key, value=value)
