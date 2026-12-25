from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1122Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1122Result:
    if not key:
        raise ValueError("E_UNIT_1122_INVALID")
    if not value:
        raise ValueError("E_UNIT_1122_INVALID")
    return Unit1122Result(key=key, value=value)
