from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1176Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1176Result:
    if not key:
        raise ValueError("E_UNIT_1176_INVALID")
    if not value:
        raise ValueError("E_UNIT_1176_INVALID")
    return Unit1176Result(key=key, value=value)
