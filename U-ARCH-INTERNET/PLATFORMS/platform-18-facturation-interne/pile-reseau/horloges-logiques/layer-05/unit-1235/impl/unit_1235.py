from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1235Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1235Result:
    if not key:
        raise ValueError("E_UNIT_1235_INVALID")
    if not value:
        raise ValueError("E_UNIT_1235_INVALID")
    return Unit1235Result(key=key, value=value)
