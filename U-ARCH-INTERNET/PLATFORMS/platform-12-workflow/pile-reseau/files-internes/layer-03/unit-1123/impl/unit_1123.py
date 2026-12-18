from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1123Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1123Result:
    if not key:
        raise ValueError("E_UNIT_1123_INVALID")
    if not value:
        raise ValueError("E_UNIT_1123_INVALID")
    return Unit1123Result(key=key, value=value)
