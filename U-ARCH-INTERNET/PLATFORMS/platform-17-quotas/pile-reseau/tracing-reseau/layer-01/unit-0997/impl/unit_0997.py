from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0997Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0997Result:
    if not key:
        raise ValueError("E_UNIT_0997_INVALID")
    if not value:
        raise ValueError("E_UNIT_0997_INVALID")
    return Unit0997Result(key=key, value=value)
