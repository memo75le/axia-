from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1312Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1312Result:
    if not key:
        raise ValueError("E_UNIT_1312_INVALID")
    if not value:
        raise ValueError("E_UNIT_1312_INVALID")
    return Unit1312Result(key=key, value=value)
