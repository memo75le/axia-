from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1195Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1195Result:
    if not key:
        raise ValueError("E_UNIT_1195_INVALID")
    if not value:
        raise ValueError("E_UNIT_1195_INVALID")
    return Unit1195Result(key=key, value=value)
