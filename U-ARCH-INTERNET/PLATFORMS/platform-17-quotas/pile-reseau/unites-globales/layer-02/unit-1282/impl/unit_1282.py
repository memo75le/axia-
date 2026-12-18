from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1282Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1282Result:
    if not key:
        raise ValueError("E_UNIT_1282_INVALID")
    if not value:
        raise ValueError("E_UNIT_1282_INVALID")
    return Unit1282Result(key=key, value=value)
