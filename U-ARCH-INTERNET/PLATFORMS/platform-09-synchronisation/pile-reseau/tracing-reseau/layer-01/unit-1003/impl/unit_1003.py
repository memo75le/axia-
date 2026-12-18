from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1003Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1003Result:
    if not key:
        raise ValueError("E_UNIT_1003_INVALID")
    if not value:
        raise ValueError("E_UNIT_1003_INVALID")
    return Unit1003Result(key=key, value=value)
