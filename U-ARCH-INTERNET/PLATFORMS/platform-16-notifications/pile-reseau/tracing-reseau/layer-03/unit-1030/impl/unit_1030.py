from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1030Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1030Result:
    if not key:
        raise ValueError("E_UNIT_1030_INVALID")
    if not value:
        raise ValueError("E_UNIT_1030_INVALID")
    return Unit1030Result(key=key, value=value)
