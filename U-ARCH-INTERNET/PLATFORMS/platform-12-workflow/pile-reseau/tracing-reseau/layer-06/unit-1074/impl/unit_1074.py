from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1074Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1074Result:
    if not key:
        raise ValueError("E_UNIT_1074_INVALID")
    if not value:
        raise ValueError("E_UNIT_1074_INVALID")
    return Unit1074Result(key=key, value=value)
