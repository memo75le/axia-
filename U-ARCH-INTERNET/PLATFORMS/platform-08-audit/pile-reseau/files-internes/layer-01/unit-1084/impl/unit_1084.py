from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1084Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1084Result:
    if not key:
        raise ValueError("E_UNIT_1084_INVALID")
    if not value:
        raise ValueError("E_UNIT_1084_INVALID")
    return Unit1084Result(key=key, value=value)
