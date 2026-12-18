from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0015Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0015Result:
    if not key:
        raise ValueError("E_UNIT_0015_INVALID")
    if not value:
        raise ValueError("E_UNIT_0015_INVALID")
    return Unit0015Result(key=key, value=value)
