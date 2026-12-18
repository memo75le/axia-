from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1023Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1023Result:
    if not key:
        raise ValueError("E_UNIT_1023_INVALID")
    if not value:
        raise ValueError("E_UNIT_1023_INVALID")
    return Unit1023Result(key=key, value=value)
