from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1042Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1042Result:
    if not key:
        raise ValueError("E_UNIT_1042_INVALID")
    if not value:
        raise ValueError("E_UNIT_1042_INVALID")
    return Unit1042Result(key=key, value=value)
