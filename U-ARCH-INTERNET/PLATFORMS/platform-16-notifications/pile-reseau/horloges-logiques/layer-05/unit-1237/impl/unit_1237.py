from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1237Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1237Result:
    if not key:
        raise ValueError("E_UNIT_1237_INVALID")
    if not value:
        raise ValueError("E_UNIT_1237_INVALID")
    return Unit1237Result(key=key, value=value)
