from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1203Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1203Result:
    if not key:
        raise ValueError("E_UNIT_1203_INVALID")
    if not value:
        raise ValueError("E_UNIT_1203_INVALID")
    return Unit1203Result(key=key, value=value)
