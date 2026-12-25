from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1284Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1284Result:
    if not key:
        raise ValueError("E_UNIT_1284_INVALID")
    if not value:
        raise ValueError("E_UNIT_1284_INVALID")
    return Unit1284Result(key=key, value=value)
