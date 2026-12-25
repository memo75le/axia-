from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1124Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1124Result:
    if not key:
        raise ValueError("E_UNIT_1124_INVALID")
    if not value:
        raise ValueError("E_UNIT_1124_INVALID")
    return Unit1124Result(key=key, value=value)
