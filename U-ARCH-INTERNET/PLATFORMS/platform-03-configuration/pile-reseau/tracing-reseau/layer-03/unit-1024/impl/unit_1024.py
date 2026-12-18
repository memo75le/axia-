from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1024Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1024Result:
    if not key:
        raise ValueError("E_UNIT_1024_INVALID")
    if not value:
        raise ValueError("E_UNIT_1024_INVALID")
    return Unit1024Result(key=key, value=value)
