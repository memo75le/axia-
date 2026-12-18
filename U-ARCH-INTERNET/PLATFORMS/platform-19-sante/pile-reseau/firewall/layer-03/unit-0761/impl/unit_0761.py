from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0761Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0761Result:
    if not key:
        raise ValueError("E_UNIT_0761_INVALID")
    if not value:
        raise ValueError("E_UNIT_0761_INVALID")
    return Unit0761Result(key=key, value=value)
