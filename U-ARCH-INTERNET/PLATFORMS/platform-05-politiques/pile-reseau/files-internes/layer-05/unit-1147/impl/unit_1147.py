from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1147Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1147Result:
    if not key:
        raise ValueError("E_UNIT_1147_INVALID")
    if not value:
        raise ValueError("E_UNIT_1147_INVALID")
    return Unit1147Result(key=key, value=value)
