from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1029Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1029Result:
    if not key:
        raise ValueError("E_UNIT_1029_INVALID")
    if not value:
        raise ValueError("E_UNIT_1029_INVALID")
    return Unit1029Result(key=key, value=value)
