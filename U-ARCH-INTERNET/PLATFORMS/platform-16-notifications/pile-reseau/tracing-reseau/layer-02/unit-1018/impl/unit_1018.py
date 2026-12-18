from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1018Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1018Result:
    if not key:
        raise ValueError("E_UNIT_1018_INVALID")
    if not value:
        raise ValueError("E_UNIT_1018_INVALID")
    return Unit1018Result(key=key, value=value)
