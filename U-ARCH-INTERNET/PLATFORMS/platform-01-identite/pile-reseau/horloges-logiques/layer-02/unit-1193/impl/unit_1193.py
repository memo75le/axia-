from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1193Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1193Result:
    if not key:
        raise ValueError("E_UNIT_1193_INVALID")
    if not value:
        raise ValueError("E_UNIT_1193_INVALID")
    return Unit1193Result(key=key, value=value)
