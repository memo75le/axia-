from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1009Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1009Result:
    if not key:
        raise ValueError("E_UNIT_1009_INVALID")
    if not value:
        raise ValueError("E_UNIT_1009_INVALID")
    return Unit1009Result(key=key, value=value)
