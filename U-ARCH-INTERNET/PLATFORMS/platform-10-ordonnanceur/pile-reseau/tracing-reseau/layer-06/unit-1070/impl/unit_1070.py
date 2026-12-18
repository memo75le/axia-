from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1070Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1070Result:
    if not key:
        raise ValueError("E_UNIT_1070_INVALID")
    if not value:
        raise ValueError("E_UNIT_1070_INVALID")
    return Unit1070Result(key=key, value=value)
