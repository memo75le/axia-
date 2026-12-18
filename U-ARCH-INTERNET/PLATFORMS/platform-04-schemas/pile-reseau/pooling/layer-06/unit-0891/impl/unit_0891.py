from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0891Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0891Result:
    if not key:
        raise ValueError("E_UNIT_0891_INVALID")
    if not value:
        raise ValueError("E_UNIT_0891_INVALID")
    return Unit0891Result(key=key, value=value)
