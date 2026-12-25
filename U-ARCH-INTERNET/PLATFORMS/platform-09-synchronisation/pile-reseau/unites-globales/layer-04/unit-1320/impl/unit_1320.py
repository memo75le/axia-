from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1320Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1320Result:
    if not key:
        raise ValueError("E_UNIT_1320_INVALID")
    if not value:
        raise ValueError("E_UNIT_1320_INVALID")
    return Unit1320Result(key=key, value=value)
