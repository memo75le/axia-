from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0508Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0508Result:
    if not key:
        raise ValueError("E_UNIT_0508_INVALID")
    if not value:
        raise ValueError("E_UNIT_0508_INVALID")
    return Unit0508Result(key=key, value=value)
