from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0520Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0520Result:
    if not key:
        raise ValueError("E_UNIT_0520_INVALID")
    if not value:
        raise ValueError("E_UNIT_0520_INVALID")
    return Unit0520Result(key=key, value=value)
