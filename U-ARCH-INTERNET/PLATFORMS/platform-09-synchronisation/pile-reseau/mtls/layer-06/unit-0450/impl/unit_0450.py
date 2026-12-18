from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0450Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0450Result:
    if not key:
        raise ValueError("E_UNIT_0450_INVALID")
    if not value:
        raise ValueError("E_UNIT_0450_INVALID")
    return Unit0450Result(key=key, value=value)
