from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1121Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1121Result:
    if not key:
        raise ValueError("E_UNIT_1121_INVALID")
    if not value:
        raise ValueError("E_UNIT_1121_INVALID")
    return Unit1121Result(key=key, value=value)
