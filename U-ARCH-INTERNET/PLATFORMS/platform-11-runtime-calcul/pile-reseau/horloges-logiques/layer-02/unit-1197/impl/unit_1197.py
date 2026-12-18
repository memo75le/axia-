from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1197Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1197Result:
    if not key:
        raise ValueError("E_UNIT_1197_INVALID")
    if not value:
        raise ValueError("E_UNIT_1197_INVALID")
    return Unit1197Result(key=key, value=value)
