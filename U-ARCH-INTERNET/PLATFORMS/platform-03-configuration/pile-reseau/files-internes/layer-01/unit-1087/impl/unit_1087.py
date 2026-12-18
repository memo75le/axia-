from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1087Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1087Result:
    if not key:
        raise ValueError("E_UNIT_1087_INVALID")
    if not value:
        raise ValueError("E_UNIT_1087_INVALID")
    return Unit1087Result(key=key, value=value)
