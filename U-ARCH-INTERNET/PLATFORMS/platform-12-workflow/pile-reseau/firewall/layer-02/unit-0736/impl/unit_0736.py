from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0736Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0736Result:
    if not key:
        raise ValueError("E_UNIT_0736_INVALID")
    if not value:
        raise ValueError("E_UNIT_0736_INVALID")
    return Unit0736Result(key=key, value=value)
