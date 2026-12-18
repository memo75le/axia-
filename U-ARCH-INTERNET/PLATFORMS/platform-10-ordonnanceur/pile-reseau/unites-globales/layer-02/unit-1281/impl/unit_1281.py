from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1281Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1281Result:
    if not key:
        raise ValueError("E_UNIT_1281_INVALID")
    if not value:
        raise ValueError("E_UNIT_1281_INVALID")
    return Unit1281Result(key=key, value=value)
