from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1212Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1212Result:
    if not key:
        raise ValueError("E_UNIT_1212_INVALID")
    if not value:
        raise ValueError("E_UNIT_1212_INVALID")
    return Unit1212Result(key=key, value=value)
