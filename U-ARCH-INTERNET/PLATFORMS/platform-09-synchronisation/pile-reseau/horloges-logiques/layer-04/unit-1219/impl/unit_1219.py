from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1219Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1219Result:
    if not key:
        raise ValueError("E_UNIT_1219_INVALID")
    if not value:
        raise ValueError("E_UNIT_1219_INVALID")
    return Unit1219Result(key=key, value=value)
