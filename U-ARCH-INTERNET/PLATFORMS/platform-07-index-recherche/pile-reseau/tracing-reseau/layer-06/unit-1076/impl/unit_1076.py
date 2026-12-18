from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1076Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1076Result:
    if not key:
        raise ValueError("E_UNIT_1076_INVALID")
    if not value:
        raise ValueError("E_UNIT_1076_INVALID")
    return Unit1076Result(key=key, value=value)
