from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1273Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1273Result:
    if not key:
        raise ValueError("E_UNIT_1273_INVALID")
    if not value:
        raise ValueError("E_UNIT_1273_INVALID")
    return Unit1273Result(key=key, value=value)
