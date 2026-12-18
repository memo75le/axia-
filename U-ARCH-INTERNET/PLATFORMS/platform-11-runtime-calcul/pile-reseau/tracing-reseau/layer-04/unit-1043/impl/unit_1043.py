from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1043Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1043Result:
    if not key:
        raise ValueError("E_UNIT_1043_INVALID")
    if not value:
        raise ValueError("E_UNIT_1043_INVALID")
    return Unit1043Result(key=key, value=value)
