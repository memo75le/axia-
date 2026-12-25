from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1104Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1104Result:
    if not key:
        raise ValueError("E_UNIT_1104_INVALID")
    if not value:
        raise ValueError("E_UNIT_1104_INVALID")
    return Unit1104Result(key=key, value=value)
