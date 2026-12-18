from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1310Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1310Result:
    if not key:
        raise ValueError("E_UNIT_1310_INVALID")
    if not value:
        raise ValueError("E_UNIT_1310_INVALID")
    return Unit1310Result(key=key, value=value)
