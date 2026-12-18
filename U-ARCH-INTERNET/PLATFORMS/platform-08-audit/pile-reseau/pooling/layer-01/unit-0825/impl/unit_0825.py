from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0825Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0825Result:
    if not key:
        raise ValueError("E_UNIT_0825_INVALID")
    if not value:
        raise ValueError("E_UNIT_0825_INVALID")
    return Unit0825Result(key=key, value=value)
