from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1206Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1206Result:
    if not key:
        raise ValueError("E_UNIT_1206_INVALID")
    if not value:
        raise ValueError("E_UNIT_1206_INVALID")
    return Unit1206Result(key=key, value=value)
