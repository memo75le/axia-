from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0500Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0500Result:
    if not key:
        raise ValueError("E_UNIT_0500_INVALID")
    if not value:
        raise ValueError("E_UNIT_0500_INVALID")
    return Unit0500Result(key=key, value=value)
