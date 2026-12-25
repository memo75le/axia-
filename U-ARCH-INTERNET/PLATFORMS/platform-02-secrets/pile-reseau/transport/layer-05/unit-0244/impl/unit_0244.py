from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0244Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0244Result:
    if not key:
        raise ValueError("E_UNIT_0244_INVALID")
    if not value:
        raise ValueError("E_UNIT_0244_INVALID")
    return Unit0244Result(key=key, value=value)
