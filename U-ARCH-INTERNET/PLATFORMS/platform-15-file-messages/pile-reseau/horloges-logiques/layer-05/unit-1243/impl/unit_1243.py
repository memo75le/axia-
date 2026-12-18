from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1243Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1243Result:
    if not key:
        raise ValueError("E_UNIT_1243_INVALID")
    if not value:
        raise ValueError("E_UNIT_1243_INVALID")
    return Unit1243Result(key=key, value=value)
