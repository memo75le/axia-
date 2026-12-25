from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1065Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1065Result:
    if not key:
        raise ValueError("E_UNIT_1065_INVALID")
    if not value:
        raise ValueError("E_UNIT_1065_INVALID")
    return Unit1065Result(key=key, value=value)
