from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1344Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1344Result:
    if not key:
        raise ValueError("E_UNIT_1344_INVALID")
    if not value:
        raise ValueError("E_UNIT_1344_INVALID")
    return Unit1344Result(key=key, value=value)
