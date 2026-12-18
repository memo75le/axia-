from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1295Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1295Result:
    if not key:
        raise ValueError("E_UNIT_1295_INVALID")
    if not value:
        raise ValueError("E_UNIT_1295_INVALID")
    return Unit1295Result(key=key, value=value)
