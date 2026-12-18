from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1055Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1055Result:
    if not key:
        raise ValueError("E_UNIT_1055_INVALID")
    if not value:
        raise ValueError("E_UNIT_1055_INVALID")
    return Unit1055Result(key=key, value=value)
