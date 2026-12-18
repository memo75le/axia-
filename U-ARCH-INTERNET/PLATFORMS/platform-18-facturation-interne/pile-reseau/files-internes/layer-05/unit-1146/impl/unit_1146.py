from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1146Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1146Result:
    if not key:
        raise ValueError("E_UNIT_1146_INVALID")
    if not value:
        raise ValueError("E_UNIT_1146_INVALID")
    return Unit1146Result(key=key, value=value)
