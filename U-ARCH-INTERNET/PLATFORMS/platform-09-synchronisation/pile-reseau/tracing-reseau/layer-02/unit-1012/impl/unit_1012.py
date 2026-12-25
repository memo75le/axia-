from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1012Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1012Result:
    if not key:
        raise ValueError("E_UNIT_1012_INVALID")
    if not value:
        raise ValueError("E_UNIT_1012_INVALID")
    return Unit1012Result(key=key, value=value)
