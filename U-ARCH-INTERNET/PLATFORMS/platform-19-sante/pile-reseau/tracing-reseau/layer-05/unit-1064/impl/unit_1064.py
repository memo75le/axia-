from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1064Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1064Result:
    if not key:
        raise ValueError("E_UNIT_1064_INVALID")
    if not value:
        raise ValueError("E_UNIT_1064_INVALID")
    return Unit1064Result(key=key, value=value)
