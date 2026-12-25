from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0953Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0953Result:
    if not key:
        raise ValueError("E_UNIT_0953_INVALID")
    if not value:
        raise ValueError("E_UNIT_0953_INVALID")
    return Unit0953Result(key=key, value=value)
