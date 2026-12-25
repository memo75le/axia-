from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1303Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1303Result:
    if not key:
        raise ValueError("E_UNIT_1303_INVALID")
    if not value:
        raise ValueError("E_UNIT_1303_INVALID")
    return Unit1303Result(key=key, value=value)
