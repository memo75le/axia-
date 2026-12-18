from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0441Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0441Result:
    if not key:
        raise ValueError("E_UNIT_0441_INVALID")
    if not value:
        raise ValueError("E_UNIT_0441_INVALID")
    return Unit0441Result(key=key, value=value)
