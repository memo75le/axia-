from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1119Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1119Result:
    if not key:
        raise ValueError("E_UNIT_1119_INVALID")
    if not value:
        raise ValueError("E_UNIT_1119_INVALID")
    return Unit1119Result(key=key, value=value)
