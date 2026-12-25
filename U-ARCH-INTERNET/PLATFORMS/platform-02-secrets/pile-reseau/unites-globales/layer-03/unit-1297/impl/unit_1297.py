from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1297Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1297Result:
    if not key:
        raise ValueError("E_UNIT_1297_INVALID")
    if not value:
        raise ValueError("E_UNIT_1297_INVALID")
    return Unit1297Result(key=key, value=value)
