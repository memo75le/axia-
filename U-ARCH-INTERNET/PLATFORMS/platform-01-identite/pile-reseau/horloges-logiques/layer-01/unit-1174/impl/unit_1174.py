from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1174Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1174Result:
    if not key:
        raise ValueError("E_UNIT_1174_INVALID")
    if not value:
        raise ValueError("E_UNIT_1174_INVALID")
    return Unit1174Result(key=key, value=value)
