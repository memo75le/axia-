from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1071Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1071Result:
    if not key:
        raise ValueError("E_UNIT_1071_INVALID")
    if not value:
        raise ValueError("E_UNIT_1071_INVALID")
    return Unit1071Result(key=key, value=value)
