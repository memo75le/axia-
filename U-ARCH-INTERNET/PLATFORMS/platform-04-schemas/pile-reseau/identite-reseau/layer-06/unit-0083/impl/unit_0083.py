from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0083Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0083Result:
    if not key:
        raise ValueError("E_UNIT_0083_INVALID")
    if not value:
        raise ValueError("E_UNIT_0083_INVALID")
    return Unit0083Result(key=key, value=value)
