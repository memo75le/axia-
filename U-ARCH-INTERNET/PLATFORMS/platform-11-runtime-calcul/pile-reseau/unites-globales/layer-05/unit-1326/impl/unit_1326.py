from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1326Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1326Result:
    if not key:
        raise ValueError("E_UNIT_1326_INVALID")
    if not value:
        raise ValueError("E_UNIT_1326_INVALID")
    return Unit1326Result(key=key, value=value)
