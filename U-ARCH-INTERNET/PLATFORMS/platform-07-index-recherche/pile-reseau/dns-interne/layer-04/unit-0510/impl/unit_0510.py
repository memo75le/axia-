from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0510Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0510Result:
    if not key:
        raise ValueError("E_UNIT_0510_INVALID")
    if not value:
        raise ValueError("E_UNIT_0510_INVALID")
    return Unit0510Result(key=key, value=value)
