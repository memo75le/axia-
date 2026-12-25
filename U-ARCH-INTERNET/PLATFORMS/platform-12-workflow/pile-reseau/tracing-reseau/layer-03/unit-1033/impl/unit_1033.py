from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1033Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1033Result:
    if not key:
        raise ValueError("E_UNIT_1033_INVALID")
    if not value:
        raise ValueError("E_UNIT_1033_INVALID")
    return Unit1033Result(key=key, value=value)
