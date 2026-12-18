from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0814Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0814Result:
    if not key:
        raise ValueError("E_UNIT_0814_INVALID")
    if not value:
        raise ValueError("E_UNIT_0814_INVALID")
    return Unit0814Result(key=key, value=value)
