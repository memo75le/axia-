from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1041Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1041Result:
    if not key:
        raise ValueError("E_UNIT_1041_INVALID")
    if not value:
        raise ValueError("E_UNIT_1041_INVALID")
    return Unit1041Result(key=key, value=value)
