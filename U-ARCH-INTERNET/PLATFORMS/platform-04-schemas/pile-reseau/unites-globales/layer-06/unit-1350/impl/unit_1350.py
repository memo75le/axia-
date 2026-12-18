from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1350Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1350Result:
    if not key:
        raise ValueError("E_UNIT_1350_INVALID")
    if not value:
        raise ValueError("E_UNIT_1350_INVALID")
    return Unit1350Result(key=key, value=value)
