from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1223Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1223Result:
    if not key:
        raise ValueError("E_UNIT_1223_INVALID")
    if not value:
        raise ValueError("E_UNIT_1223_INVALID")
    return Unit1223Result(key=key, value=value)
