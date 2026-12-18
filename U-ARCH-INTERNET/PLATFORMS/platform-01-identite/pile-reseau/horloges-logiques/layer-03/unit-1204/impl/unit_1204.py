from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1204Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1204Result:
    if not key:
        raise ValueError("E_UNIT_1204_INVALID")
    if not value:
        raise ValueError("E_UNIT_1204_INVALID")
    return Unit1204Result(key=key, value=value)
