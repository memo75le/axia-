from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1170Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1170Result:
    if not key:
        raise ValueError("E_UNIT_1170_INVALID")
    if not value:
        raise ValueError("E_UNIT_1170_INVALID")
    return Unit1170Result(key=key, value=value)
