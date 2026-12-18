from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0488Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0488Result:
    if not key:
        raise ValueError("E_UNIT_0488_INVALID")
    if not value:
        raise ValueError("E_UNIT_0488_INVALID")
    return Unit0488Result(key=key, value=value)
