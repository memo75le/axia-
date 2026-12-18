from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1075Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1075Result:
    if not key:
        raise ValueError("E_UNIT_1075_INVALID")
    if not value:
        raise ValueError("E_UNIT_1075_INVALID")
    return Unit1075Result(key=key, value=value)
