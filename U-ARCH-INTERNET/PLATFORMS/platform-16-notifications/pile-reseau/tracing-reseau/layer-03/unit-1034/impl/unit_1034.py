from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1034Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1034Result:
    if not key:
        raise ValueError("E_UNIT_1034_INVALID")
    if not value:
        raise ValueError("E_UNIT_1034_INVALID")
    return Unit1034Result(key=key, value=value)
