from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1191Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1191Result:
    if not key:
        raise ValueError("E_UNIT_1191_INVALID")
    if not value:
        raise ValueError("E_UNIT_1191_INVALID")
    return Unit1191Result(key=key, value=value)
