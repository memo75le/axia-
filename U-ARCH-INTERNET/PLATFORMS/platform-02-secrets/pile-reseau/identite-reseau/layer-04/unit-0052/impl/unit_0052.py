from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0052Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0052Result:
    if not key:
        raise ValueError("E_UNIT_0052_INVALID")
    if not value:
        raise ValueError("E_UNIT_0052_INVALID")
    return Unit0052Result(key=key, value=value)
