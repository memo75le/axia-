from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1252Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1252Result:
    if not key:
        raise ValueError("E_UNIT_1252_INVALID")
    if not value:
        raise ValueError("E_UNIT_1252_INVALID")
    return Unit1252Result(key=key, value=value)
