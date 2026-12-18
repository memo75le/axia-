from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1217Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1217Result:
    if not key:
        raise ValueError("E_UNIT_1217_INVALID")
    if not value:
        raise ValueError("E_UNIT_1217_INVALID")
    return Unit1217Result(key=key, value=value)
