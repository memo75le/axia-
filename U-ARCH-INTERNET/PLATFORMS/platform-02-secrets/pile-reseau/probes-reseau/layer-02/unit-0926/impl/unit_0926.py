from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0926Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0926Result:
    if not key:
        raise ValueError("E_UNIT_0926_INVALID")
    if not value:
        raise ValueError("E_UNIT_0926_INVALID")
    return Unit0926Result(key=key, value=value)
