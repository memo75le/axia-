from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1220Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1220Result:
    if not key:
        raise ValueError("E_UNIT_1220_INVALID")
    if not value:
        raise ValueError("E_UNIT_1220_INVALID")
    return Unit1220Result(key=key, value=value)
