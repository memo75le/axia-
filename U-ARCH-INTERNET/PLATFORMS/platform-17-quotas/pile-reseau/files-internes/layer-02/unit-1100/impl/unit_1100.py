from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1100Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1100Result:
    if not key:
        raise ValueError("E_UNIT_1100_INVALID")
    if not value:
        raise ValueError("E_UNIT_1100_INVALID")
    return Unit1100Result(key=key, value=value)
