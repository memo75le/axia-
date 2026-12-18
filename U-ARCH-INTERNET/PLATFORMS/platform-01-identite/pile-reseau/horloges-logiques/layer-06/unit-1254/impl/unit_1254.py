from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1254Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1254Result:
    if not key:
        raise ValueError("E_UNIT_1254_INVALID")
    if not value:
        raise ValueError("E_UNIT_1254_INVALID")
    return Unit1254Result(key=key, value=value)
