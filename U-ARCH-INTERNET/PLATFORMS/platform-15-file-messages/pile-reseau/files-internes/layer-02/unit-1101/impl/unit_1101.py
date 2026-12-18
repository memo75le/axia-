from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1101Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1101Result:
    if not key:
        raise ValueError("E_UNIT_1101_INVALID")
    if not value:
        raise ValueError("E_UNIT_1101_INVALID")
    return Unit1101Result(key=key, value=value)
