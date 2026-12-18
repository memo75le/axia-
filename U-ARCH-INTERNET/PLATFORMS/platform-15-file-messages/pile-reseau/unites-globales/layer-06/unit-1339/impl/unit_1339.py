from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1339Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1339Result:
    if not key:
        raise ValueError("E_UNIT_1339_INVALID")
    if not value:
        raise ValueError("E_UNIT_1339_INVALID")
    return Unit1339Result(key=key, value=value)
