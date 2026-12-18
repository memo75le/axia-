from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1214Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1214Result:
    if not key:
        raise ValueError("E_UNIT_1214_INVALID")
    if not value:
        raise ValueError("E_UNIT_1214_INVALID")
    return Unit1214Result(key=key, value=value)
