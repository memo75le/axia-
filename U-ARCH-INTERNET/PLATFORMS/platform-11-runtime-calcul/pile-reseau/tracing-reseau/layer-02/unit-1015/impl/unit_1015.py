from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1015Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1015Result:
    if not key:
        raise ValueError("E_UNIT_1015_INVALID")
    if not value:
        raise ValueError("E_UNIT_1015_INVALID")
    return Unit1015Result(key=key, value=value)
