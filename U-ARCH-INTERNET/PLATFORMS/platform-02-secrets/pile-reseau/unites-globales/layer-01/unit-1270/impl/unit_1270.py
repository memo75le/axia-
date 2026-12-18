from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1270Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1270Result:
    if not key:
        raise ValueError("E_UNIT_1270_INVALID")
    if not value:
        raise ValueError("E_UNIT_1270_INVALID")
    return Unit1270Result(key=key, value=value)
