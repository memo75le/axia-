from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1300Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1300Result:
    if not key:
        raise ValueError("E_UNIT_1300_INVALID")
    if not value:
        raise ValueError("E_UNIT_1300_INVALID")
    return Unit1300Result(key=key, value=value)
