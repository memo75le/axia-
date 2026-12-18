from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1277Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1277Result:
    if not key:
        raise ValueError("E_UNIT_1277_INVALID")
    if not value:
        raise ValueError("E_UNIT_1277_INVALID")
    return Unit1277Result(key=key, value=value)
