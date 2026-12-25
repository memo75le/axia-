from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1053Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1053Result:
    if not key:
        raise ValueError("E_UNIT_1053_INVALID")
    if not value:
        raise ValueError("E_UNIT_1053_INVALID")
    return Unit1053Result(key=key, value=value)
