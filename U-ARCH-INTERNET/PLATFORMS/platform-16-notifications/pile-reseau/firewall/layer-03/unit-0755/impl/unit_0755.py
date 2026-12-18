from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0755Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0755Result:
    if not key:
        raise ValueError("E_UNIT_0755_INVALID")
    if not value:
        raise ValueError("E_UNIT_0755_INVALID")
    return Unit0755Result(key=key, value=value)
