from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1099Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1099Result:
    if not key:
        raise ValueError("E_UNIT_1099_INVALID")
    if not value:
        raise ValueError("E_UNIT_1099_INVALID")
    return Unit1099Result(key=key, value=value)
