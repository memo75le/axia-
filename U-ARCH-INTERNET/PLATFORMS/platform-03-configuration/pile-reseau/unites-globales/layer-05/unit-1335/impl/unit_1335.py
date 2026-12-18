from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1335Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1335Result:
    if not key:
        raise ValueError("E_UNIT_1335_INVALID")
    if not value:
        raise ValueError("E_UNIT_1335_INVALID")
    return Unit1335Result(key=key, value=value)
