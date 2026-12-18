from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1105Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1105Result:
    if not key:
        raise ValueError("E_UNIT_1105_INVALID")
    if not value:
        raise ValueError("E_UNIT_1105_INVALID")
    return Unit1105Result(key=key, value=value)
