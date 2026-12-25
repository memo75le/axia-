from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0120Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0120Result:
    if not key:
        raise ValueError("E_UNIT_0120_INVALID")
    if not value:
        raise ValueError("E_UNIT_0120_INVALID")
    return Unit0120Result(key=key, value=value)
