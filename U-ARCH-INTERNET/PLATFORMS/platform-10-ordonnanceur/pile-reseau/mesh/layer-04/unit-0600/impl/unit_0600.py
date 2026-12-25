from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0600Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0600Result:
    if not key:
        raise ValueError("E_UNIT_0600_INVALID")
    if not value:
        raise ValueError("E_UNIT_0600_INVALID")
    return Unit0600Result(key=key, value=value)
