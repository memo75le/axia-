from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0177Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0177Result:
    if not key:
        raise ValueError("E_UNIT_0177_INVALID")
    if not value:
        raise ValueError("E_UNIT_0177_INVALID")
    return Unit0177Result(key=key, value=value)
