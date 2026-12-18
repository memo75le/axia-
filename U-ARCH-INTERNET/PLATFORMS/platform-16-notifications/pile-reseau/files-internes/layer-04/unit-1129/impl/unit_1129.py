from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1129Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1129Result:
    if not key:
        raise ValueError("E_UNIT_1129_INVALID")
    if not value:
        raise ValueError("E_UNIT_1129_INVALID")
    return Unit1129Result(key=key, value=value)
