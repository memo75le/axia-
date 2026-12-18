from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1135Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1135Result:
    if not key:
        raise ValueError("E_UNIT_1135_INVALID")
    if not value:
        raise ValueError("E_UNIT_1135_INVALID")
    return Unit1135Result(key=key, value=value)
