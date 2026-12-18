from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1202Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1202Result:
    if not key:
        raise ValueError("E_UNIT_1202_INVALID")
    if not value:
        raise ValueError("E_UNIT_1202_INVALID")
    return Unit1202Result(key=key, value=value)
