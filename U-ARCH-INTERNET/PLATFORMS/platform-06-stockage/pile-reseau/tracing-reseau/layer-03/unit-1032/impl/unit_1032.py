from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1032Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1032Result:
    if not key:
        raise ValueError("E_UNIT_1032_INVALID")
    if not value:
        raise ValueError("E_UNIT_1032_INVALID")
    return Unit1032Result(key=key, value=value)
