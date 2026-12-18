from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1144Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1144Result:
    if not key:
        raise ValueError("E_UNIT_1144_INVALID")
    if not value:
        raise ValueError("E_UNIT_1144_INVALID")
    return Unit1144Result(key=key, value=value)
