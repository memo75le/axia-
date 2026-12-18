from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0307Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0307Result:
    if not key:
        raise ValueError("E_UNIT_0307_INVALID")
    if not value:
        raise ValueError("E_UNIT_0307_INVALID")
    return Unit0307Result(key=key, value=value)
