from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1304Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1304Result:
    if not key:
        raise ValueError("E_UNIT_1304_INVALID")
    if not value:
        raise ValueError("E_UNIT_1304_INVALID")
    return Unit1304Result(key=key, value=value)
