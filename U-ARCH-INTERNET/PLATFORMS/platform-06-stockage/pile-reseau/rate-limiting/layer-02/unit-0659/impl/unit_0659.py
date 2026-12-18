from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0659Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0659Result:
    if not key:
        raise ValueError("E_UNIT_0659_INVALID")
    if not value:
        raise ValueError("E_UNIT_0659_INVALID")
    return Unit0659Result(key=key, value=value)
