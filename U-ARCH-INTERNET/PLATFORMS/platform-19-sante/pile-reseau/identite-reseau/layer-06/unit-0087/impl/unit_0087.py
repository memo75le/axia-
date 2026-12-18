from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0087Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0087Result:
    if not key:
        raise ValueError("E_UNIT_0087_INVALID")
    if not value:
        raise ValueError("E_UNIT_0087_INVALID")
    return Unit0087Result(key=key, value=value)
