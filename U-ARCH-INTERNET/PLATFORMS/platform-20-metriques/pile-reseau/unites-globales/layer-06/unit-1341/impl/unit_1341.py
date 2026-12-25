from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1341Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1341Result:
    if not key:
        raise ValueError("E_UNIT_1341_INVALID")
    if not value:
        raise ValueError("E_UNIT_1341_INVALID")
    return Unit1341Result(key=key, value=value)
