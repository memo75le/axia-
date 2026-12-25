from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1040Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1040Result:
    if not key:
        raise ValueError("E_UNIT_1040_INVALID")
    if not value:
        raise ValueError("E_UNIT_1040_INVALID")
    return Unit1040Result(key=key, value=value)
