from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1014Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1014Result:
    if not key:
        raise ValueError("E_UNIT_1014_INVALID")
    if not value:
        raise ValueError("E_UNIT_1014_INVALID")
    return Unit1014Result(key=key, value=value)
