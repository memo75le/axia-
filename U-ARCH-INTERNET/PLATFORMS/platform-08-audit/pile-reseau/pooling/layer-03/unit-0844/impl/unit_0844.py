from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0844Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0844Result:
    if not key:
        raise ValueError("E_UNIT_0844_INVALID")
    if not value:
        raise ValueError("E_UNIT_0844_INVALID")
    return Unit0844Result(key=key, value=value)
