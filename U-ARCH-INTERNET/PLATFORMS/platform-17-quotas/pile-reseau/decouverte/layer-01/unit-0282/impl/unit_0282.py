from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0282Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0282Result:
    if not key:
        raise ValueError("E_UNIT_0282_INVALID")
    if not value:
        raise ValueError("E_UNIT_0282_INVALID")
    return Unit0282Result(key=key, value=value)
