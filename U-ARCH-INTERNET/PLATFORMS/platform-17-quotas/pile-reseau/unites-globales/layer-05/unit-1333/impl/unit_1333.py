from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1333Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1333Result:
    if not key:
        raise ValueError("E_UNIT_1333_INVALID")
    if not value:
        raise ValueError("E_UNIT_1333_INVALID")
    return Unit1333Result(key=key, value=value)
