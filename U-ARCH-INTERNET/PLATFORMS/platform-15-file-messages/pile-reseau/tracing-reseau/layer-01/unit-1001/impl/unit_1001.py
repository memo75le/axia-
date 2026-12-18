from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1001Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1001Result:
    if not key:
        raise ValueError("E_UNIT_1001_INVALID")
    if not value:
        raise ValueError("E_UNIT_1001_INVALID")
    return Unit1001Result(key=key, value=value)
