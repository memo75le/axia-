from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1296Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1296Result:
    if not key:
        raise ValueError("E_UNIT_1296_INVALID")
    if not value:
        raise ValueError("E_UNIT_1296_INVALID")
    return Unit1296Result(key=key, value=value)
