from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0185Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0185Result:
    if not key:
        raise ValueError("E_UNIT_0185_INVALID")
    if not value:
        raise ValueError("E_UNIT_0185_INVALID")
    return Unit0185Result(key=key, value=value)
