from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1025Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1025Result:
    if not key:
        raise ValueError("E_UNIT_1025_INVALID")
    if not value:
        raise ValueError("E_UNIT_1025_INVALID")
    return Unit1025Result(key=key, value=value)
