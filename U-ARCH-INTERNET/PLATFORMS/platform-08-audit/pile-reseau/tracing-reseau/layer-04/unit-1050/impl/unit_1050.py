from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1050Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1050Result:
    if not key:
        raise ValueError("E_UNIT_1050_INVALID")
    if not value:
        raise ValueError("E_UNIT_1050_INVALID")
    return Unit1050Result(key=key, value=value)
