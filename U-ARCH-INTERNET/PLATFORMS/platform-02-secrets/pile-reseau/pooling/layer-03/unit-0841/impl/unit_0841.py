from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0841Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0841Result:
    if not key:
        raise ValueError("E_UNIT_0841_INVALID")
    if not value:
        raise ValueError("E_UNIT_0841_INVALID")
    return Unit0841Result(key=key, value=value)
