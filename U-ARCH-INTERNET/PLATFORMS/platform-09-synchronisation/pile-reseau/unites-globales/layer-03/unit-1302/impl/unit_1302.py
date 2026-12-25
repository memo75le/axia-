from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1302Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1302Result:
    if not key:
        raise ValueError("E_UNIT_1302_INVALID")
    if not value:
        raise ValueError("E_UNIT_1302_INVALID")
    return Unit1302Result(key=key, value=value)
