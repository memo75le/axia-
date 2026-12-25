from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1173Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1173Result:
    if not key:
        raise ValueError("E_UNIT_1173_INVALID")
    if not value:
        raise ValueError("E_UNIT_1173_INVALID")
    return Unit1173Result(key=key, value=value)
