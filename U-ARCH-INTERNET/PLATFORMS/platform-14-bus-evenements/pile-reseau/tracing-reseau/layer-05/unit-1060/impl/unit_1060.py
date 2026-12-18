from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1060Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1060Result:
    if not key:
        raise ValueError("E_UNIT_1060_INVALID")
    if not value:
        raise ValueError("E_UNIT_1060_INVALID")
    return Unit1060Result(key=key, value=value)
