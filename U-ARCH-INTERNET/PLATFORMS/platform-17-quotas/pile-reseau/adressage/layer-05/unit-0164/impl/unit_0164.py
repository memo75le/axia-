from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0164Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0164Result:
    if not key:
        raise ValueError("E_UNIT_0164_INVALID")
    if not value:
        raise ValueError("E_UNIT_0164_INVALID")
    return Unit0164Result(key=key, value=value)
