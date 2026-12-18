from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1188Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1188Result:
    if not key:
        raise ValueError("E_UNIT_1188_INVALID")
    if not value:
        raise ValueError("E_UNIT_1188_INVALID")
    return Unit1188Result(key=key, value=value)
