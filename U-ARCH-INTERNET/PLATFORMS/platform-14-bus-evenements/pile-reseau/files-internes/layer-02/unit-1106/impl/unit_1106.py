from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1106Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1106Result:
    if not key:
        raise ValueError("E_UNIT_1106_INVALID")
    if not value:
        raise ValueError("E_UNIT_1106_INVALID")
    return Unit1106Result(key=key, value=value)
