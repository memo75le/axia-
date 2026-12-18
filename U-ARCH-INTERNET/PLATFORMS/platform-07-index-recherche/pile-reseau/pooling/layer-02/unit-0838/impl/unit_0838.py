from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0838Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0838Result:
    if not key:
        raise ValueError("E_UNIT_0838_INVALID")
    if not value:
        raise ValueError("E_UNIT_0838_INVALID")
    return Unit0838Result(key=key, value=value)
