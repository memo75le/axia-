from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1112Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1112Result:
    if not key:
        raise ValueError("E_UNIT_1112_INVALID")
    if not value:
        raise ValueError("E_UNIT_1112_INVALID")
    return Unit1112Result(key=key, value=value)
