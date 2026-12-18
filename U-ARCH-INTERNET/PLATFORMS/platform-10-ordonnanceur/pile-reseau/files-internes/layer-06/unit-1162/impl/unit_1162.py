from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1162Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1162Result:
    if not key:
        raise ValueError("E_UNIT_1162_INVALID")
    if not value:
        raise ValueError("E_UNIT_1162_INVALID")
    return Unit1162Result(key=key, value=value)
