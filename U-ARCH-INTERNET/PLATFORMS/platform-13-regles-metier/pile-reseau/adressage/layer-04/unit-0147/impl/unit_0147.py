from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0147Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0147Result:
    if not key:
        raise ValueError("E_UNIT_0147_INVALID")
    if not value:
        raise ValueError("E_UNIT_0147_INVALID")
    return Unit0147Result(key=key, value=value)
