from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1159Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1159Result:
    if not key:
        raise ValueError("E_UNIT_1159_INVALID")
    if not value:
        raise ValueError("E_UNIT_1159_INVALID")
    return Unit1159Result(key=key, value=value)
