from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1037Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1037Result:
    if not key:
        raise ValueError("E_UNIT_1037_INVALID")
    if not value:
        raise ValueError("E_UNIT_1037_INVALID")
    return Unit1037Result(key=key, value=value)
