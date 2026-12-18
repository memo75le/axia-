from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1161Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1161Result:
    if not key:
        raise ValueError("E_UNIT_1161_INVALID")
    if not value:
        raise ValueError("E_UNIT_1161_INVALID")
    return Unit1161Result(key=key, value=value)
