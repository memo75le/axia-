from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1213Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1213Result:
    if not key:
        raise ValueError("E_UNIT_1213_INVALID")
    if not value:
        raise ValueError("E_UNIT_1213_INVALID")
    return Unit1213Result(key=key, value=value)
