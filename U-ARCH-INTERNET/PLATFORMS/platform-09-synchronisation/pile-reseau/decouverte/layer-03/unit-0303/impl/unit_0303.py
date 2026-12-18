from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0303Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0303Result:
    if not key:
        raise ValueError("E_UNIT_0303_INVALID")
    if not value:
        raise ValueError("E_UNIT_0303_INVALID")
    return Unit0303Result(key=key, value=value)
