from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1088Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1088Result:
    if not key:
        raise ValueError("E_UNIT_1088_INVALID")
    if not value:
        raise ValueError("E_UNIT_1088_INVALID")
    return Unit1088Result(key=key, value=value)
