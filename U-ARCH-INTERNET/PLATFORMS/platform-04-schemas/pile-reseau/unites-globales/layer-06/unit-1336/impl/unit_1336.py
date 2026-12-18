from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1336Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1336Result:
    if not key:
        raise ValueError("E_UNIT_1336_INVALID")
    if not value:
        raise ValueError("E_UNIT_1336_INVALID")
    return Unit1336Result(key=key, value=value)
