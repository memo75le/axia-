from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0513Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0513Result:
    if not key:
        raise ValueError("E_UNIT_0513_INVALID")
    if not value:
        raise ValueError("E_UNIT_0513_INVALID")
    return Unit0513Result(key=key, value=value)
