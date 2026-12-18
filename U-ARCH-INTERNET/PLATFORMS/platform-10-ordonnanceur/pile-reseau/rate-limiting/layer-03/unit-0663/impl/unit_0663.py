from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0663Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0663Result:
    if not key:
        raise ValueError("E_UNIT_0663_INVALID")
    if not value:
        raise ValueError("E_UNIT_0663_INVALID")
    return Unit0663Result(key=key, value=value)
