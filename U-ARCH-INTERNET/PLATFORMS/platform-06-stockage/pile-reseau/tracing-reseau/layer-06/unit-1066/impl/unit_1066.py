from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1066Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1066Result:
    if not key:
        raise ValueError("E_UNIT_1066_INVALID")
    if not value:
        raise ValueError("E_UNIT_1066_INVALID")
    return Unit1066Result(key=key, value=value)
