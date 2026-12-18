from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1251Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1251Result:
    if not key:
        raise ValueError("E_UNIT_1251_INVALID")
    if not value:
        raise ValueError("E_UNIT_1251_INVALID")
    return Unit1251Result(key=key, value=value)
