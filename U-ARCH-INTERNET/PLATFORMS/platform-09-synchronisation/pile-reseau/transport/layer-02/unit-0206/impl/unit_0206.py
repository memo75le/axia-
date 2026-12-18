from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0206Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0206Result:
    if not key:
        raise ValueError("E_UNIT_0206_INVALID")
    if not value:
        raise ValueError("E_UNIT_0206_INVALID")
    return Unit0206Result(key=key, value=value)
