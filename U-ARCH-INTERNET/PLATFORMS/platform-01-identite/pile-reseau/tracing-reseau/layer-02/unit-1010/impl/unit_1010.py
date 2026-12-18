from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1010Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1010Result:
    if not key:
        raise ValueError("E_UNIT_1010_INVALID")
    if not value:
        raise ValueError("E_UNIT_1010_INVALID")
    return Unit1010Result(key=key, value=value)
