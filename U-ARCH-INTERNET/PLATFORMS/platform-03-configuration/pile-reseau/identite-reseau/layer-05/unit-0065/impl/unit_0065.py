from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0065Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0065Result:
    if not key:
        raise ValueError("E_UNIT_0065_INVALID")
    if not value:
        raise ValueError("E_UNIT_0065_INVALID")
    return Unit0065Result(key=key, value=value)
