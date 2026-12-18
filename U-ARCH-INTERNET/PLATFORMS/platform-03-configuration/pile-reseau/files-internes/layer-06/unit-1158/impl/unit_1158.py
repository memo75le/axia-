from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1158Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1158Result:
    if not key:
        raise ValueError("E_UNIT_1158_INVALID")
    if not value:
        raise ValueError("E_UNIT_1158_INVALID")
    return Unit1158Result(key=key, value=value)
