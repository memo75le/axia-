from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0503Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0503Result:
    if not key:
        raise ValueError("E_UNIT_0503_INVALID")
    if not value:
        raise ValueError("E_UNIT_0503_INVALID")
    return Unit0503Result(key=key, value=value)
