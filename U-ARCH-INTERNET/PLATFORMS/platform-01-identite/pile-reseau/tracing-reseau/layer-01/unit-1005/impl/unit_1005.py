from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1005Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1005Result:
    if not key:
        raise ValueError("E_UNIT_1005_INVALID")
    if not value:
        raise ValueError("E_UNIT_1005_INVALID")
    return Unit1005Result(key=key, value=value)
