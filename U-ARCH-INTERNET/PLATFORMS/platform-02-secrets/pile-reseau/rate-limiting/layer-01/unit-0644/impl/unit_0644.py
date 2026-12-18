from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0644Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0644Result:
    if not key:
        raise ValueError("E_UNIT_0644_INVALID")
    if not value:
        raise ValueError("E_UNIT_0644_INVALID")
    return Unit0644Result(key=key, value=value)
