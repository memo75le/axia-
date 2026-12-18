from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1228Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1228Result:
    if not key:
        raise ValueError("E_UNIT_1228_INVALID")
    if not value:
        raise ValueError("E_UNIT_1228_INVALID")
    return Unit1228Result(key=key, value=value)
