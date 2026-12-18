from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0560Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0560Result:
    if not key:
        raise ValueError("E_UNIT_0560_INVALID")
    if not value:
        raise ValueError("E_UNIT_0560_INVALID")
    return Unit0560Result(key=key, value=value)
