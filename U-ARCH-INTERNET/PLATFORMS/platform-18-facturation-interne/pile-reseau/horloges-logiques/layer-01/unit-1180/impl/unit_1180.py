from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1180Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1180Result:
    if not key:
        raise ValueError("E_UNIT_1180_INVALID")
    if not value:
        raise ValueError("E_UNIT_1180_INVALID")
    return Unit1180Result(key=key, value=value)
