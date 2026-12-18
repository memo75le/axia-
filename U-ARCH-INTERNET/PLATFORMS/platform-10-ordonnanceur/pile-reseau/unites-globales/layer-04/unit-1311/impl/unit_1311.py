from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1311Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1311Result:
    if not key:
        raise ValueError("E_UNIT_1311_INVALID")
    if not value:
        raise ValueError("E_UNIT_1311_INVALID")
    return Unit1311Result(key=key, value=value)
