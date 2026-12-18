from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0452Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0452Result:
    if not key:
        raise ValueError("E_UNIT_0452_INVALID")
    if not value:
        raise ValueError("E_UNIT_0452_INVALID")
    return Unit0452Result(key=key, value=value)
