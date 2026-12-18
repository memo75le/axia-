from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1279Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1279Result:
    if not key:
        raise ValueError("E_UNIT_1279_INVALID")
    if not value:
        raise ValueError("E_UNIT_1279_INVALID")
    return Unit1279Result(key=key, value=value)
