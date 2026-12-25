from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1249Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1249Result:
    if not key:
        raise ValueError("E_UNIT_1249_INVALID")
    if not value:
        raise ValueError("E_UNIT_1249_INVALID")
    return Unit1249Result(key=key, value=value)
