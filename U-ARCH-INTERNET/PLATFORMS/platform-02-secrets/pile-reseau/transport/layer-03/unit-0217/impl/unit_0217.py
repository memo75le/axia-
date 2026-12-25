from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0217Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0217Result:
    if not key:
        raise ValueError("E_UNIT_0217_INVALID")
    if not value:
        raise ValueError("E_UNIT_0217_INVALID")
    return Unit0217Result(key=key, value=value)
