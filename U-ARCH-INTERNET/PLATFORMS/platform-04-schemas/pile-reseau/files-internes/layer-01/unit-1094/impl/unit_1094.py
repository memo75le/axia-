from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1094Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1094Result:
    if not key:
        raise ValueError("E_UNIT_1094_INVALID")
    if not value:
        raise ValueError("E_UNIT_1094_INVALID")
    return Unit1094Result(key=key, value=value)
