from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1098Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1098Result:
    if not key:
        raise ValueError("E_UNIT_1098_INVALID")
    if not value:
        raise ValueError("E_UNIT_1098_INVALID")
    return Unit1098Result(key=key, value=value)
