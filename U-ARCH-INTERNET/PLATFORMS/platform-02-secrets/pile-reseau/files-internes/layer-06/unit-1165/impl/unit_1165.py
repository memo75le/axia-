from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1165Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1165Result:
    if not key:
        raise ValueError("E_UNIT_1165_INVALID")
    if not value:
        raise ValueError("E_UNIT_1165_INVALID")
    return Unit1165Result(key=key, value=value)
