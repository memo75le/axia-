from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0291Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0291Result:
    if not key:
        raise ValueError("E_UNIT_0291_INVALID")
    if not value:
        raise ValueError("E_UNIT_0291_INVALID")
    return Unit0291Result(key=key, value=value)
