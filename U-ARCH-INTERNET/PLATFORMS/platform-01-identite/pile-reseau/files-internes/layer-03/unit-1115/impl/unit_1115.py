from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1115Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1115Result:
    if not key:
        raise ValueError("E_UNIT_1115_INVALID")
    if not value:
        raise ValueError("E_UNIT_1115_INVALID")
    return Unit1115Result(key=key, value=value)
