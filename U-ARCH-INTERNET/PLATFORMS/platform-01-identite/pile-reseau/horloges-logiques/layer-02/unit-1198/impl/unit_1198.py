from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1198Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1198Result:
    if not key:
        raise ValueError("E_UNIT_1198_INVALID")
    if not value:
        raise ValueError("E_UNIT_1198_INVALID")
    return Unit1198Result(key=key, value=value)
