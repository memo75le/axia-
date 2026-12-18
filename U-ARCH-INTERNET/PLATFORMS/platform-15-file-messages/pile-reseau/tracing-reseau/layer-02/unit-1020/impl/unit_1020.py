from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1020Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1020Result:
    if not key:
        raise ValueError("E_UNIT_1020_INVALID")
    if not value:
        raise ValueError("E_UNIT_1020_INVALID")
    return Unit1020Result(key=key, value=value)
