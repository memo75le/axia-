from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1241Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1241Result:
    if not key:
        raise ValueError("E_UNIT_1241_INVALID")
    if not value:
        raise ValueError("E_UNIT_1241_INVALID")
    return Unit1241Result(key=key, value=value)
