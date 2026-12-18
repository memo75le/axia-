from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1046Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1046Result:
    if not key:
        raise ValueError("E_UNIT_1046_INVALID")
    if not value:
        raise ValueError("E_UNIT_1046_INVALID")
    return Unit1046Result(key=key, value=value)
