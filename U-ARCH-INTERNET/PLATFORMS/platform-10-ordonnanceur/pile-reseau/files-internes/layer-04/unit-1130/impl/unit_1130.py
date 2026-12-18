from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1130Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1130Result:
    if not key:
        raise ValueError("E_UNIT_1130_INVALID")
    if not value:
        raise ValueError("E_UNIT_1130_INVALID")
    return Unit1130Result(key=key, value=value)
