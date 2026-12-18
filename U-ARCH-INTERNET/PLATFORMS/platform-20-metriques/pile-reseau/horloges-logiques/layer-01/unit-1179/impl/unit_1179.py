from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1179Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1179Result:
    if not key:
        raise ValueError("E_UNIT_1179_INVALID")
    if not value:
        raise ValueError("E_UNIT_1179_INVALID")
    return Unit1179Result(key=key, value=value)
