from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1022Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1022Result:
    if not key:
        raise ValueError("E_UNIT_1022_INVALID")
    if not value:
        raise ValueError("E_UNIT_1022_INVALID")
    return Unit1022Result(key=key, value=value)
