from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0153Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0153Result:
    if not key:
        raise ValueError("E_UNIT_0153_INVALID")
    if not value:
        raise ValueError("E_UNIT_0153_INVALID")
    return Unit0153Result(key=key, value=value)
