from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1091Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1091Result:
    if not key:
        raise ValueError("E_UNIT_1091_INVALID")
    if not value:
        raise ValueError("E_UNIT_1091_INVALID")
    return Unit1091Result(key=key, value=value)
