from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1160Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1160Result:
    if not key:
        raise ValueError("E_UNIT_1160_INVALID")
    if not value:
        raise ValueError("E_UNIT_1160_INVALID")
    return Unit1160Result(key=key, value=value)
