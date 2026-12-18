from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1004Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1004Result:
    if not key:
        raise ValueError("E_UNIT_1004_INVALID")
    if not value:
        raise ValueError("E_UNIT_1004_INVALID")
    return Unit1004Result(key=key, value=value)
