from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1138Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1138Result:
    if not key:
        raise ValueError("E_UNIT_1138_INVALID")
    if not value:
        raise ValueError("E_UNIT_1138_INVALID")
    return Unit1138Result(key=key, value=value)
