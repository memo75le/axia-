from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0632Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0632Result:
    if not key:
        raise ValueError("E_UNIT_0632_INVALID")
    if not value:
        raise ValueError("E_UNIT_0632_INVALID")
    return Unit0632Result(key=key, value=value)
