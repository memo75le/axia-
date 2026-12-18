from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1054Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1054Result:
    if not key:
        raise ValueError("E_UNIT_1054_INVALID")
    if not value:
        raise ValueError("E_UNIT_1054_INVALID")
    return Unit1054Result(key=key, value=value)
