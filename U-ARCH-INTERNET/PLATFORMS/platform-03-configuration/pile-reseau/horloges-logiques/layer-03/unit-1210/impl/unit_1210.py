from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1210Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1210Result:
    if not key:
        raise ValueError("E_UNIT_1210_INVALID")
    if not value:
        raise ValueError("E_UNIT_1210_INVALID")
    return Unit1210Result(key=key, value=value)
