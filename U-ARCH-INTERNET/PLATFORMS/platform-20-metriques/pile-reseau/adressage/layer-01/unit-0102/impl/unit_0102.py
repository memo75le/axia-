from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0102Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0102Result:
    if not key:
        raise ValueError("E_UNIT_0102_INVALID")
    if not value:
        raise ValueError("E_UNIT_0102_INVALID")
    return Unit0102Result(key=key, value=value)
