from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1221Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1221Result:
    if not key:
        raise ValueError("E_UNIT_1221_INVALID")
    if not value:
        raise ValueError("E_UNIT_1221_INVALID")
    return Unit1221Result(key=key, value=value)
