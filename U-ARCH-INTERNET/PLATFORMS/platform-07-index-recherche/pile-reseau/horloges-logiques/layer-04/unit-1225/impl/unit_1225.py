from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1225Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1225Result:
    if not key:
        raise ValueError("E_UNIT_1225_INVALID")
    if not value:
        raise ValueError("E_UNIT_1225_INVALID")
    return Unit1225Result(key=key, value=value)
