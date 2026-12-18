from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0996Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0996Result:
    if not key:
        raise ValueError("E_UNIT_0996_INVALID")
    if not value:
        raise ValueError("E_UNIT_0996_INVALID")
    return Unit0996Result(key=key, value=value)
