from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1109Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1109Result:
    if not key:
        raise ValueError("E_UNIT_1109_INVALID")
    if not value:
        raise ValueError("E_UNIT_1109_INVALID")
    return Unit1109Result(key=key, value=value)
