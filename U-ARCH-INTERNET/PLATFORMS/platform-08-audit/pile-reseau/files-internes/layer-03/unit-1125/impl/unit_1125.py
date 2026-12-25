from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1125Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1125Result:
    if not key:
        raise ValueError("E_UNIT_1125_INVALID")
    if not value:
        raise ValueError("E_UNIT_1125_INVALID")
    return Unit1125Result(key=key, value=value)
