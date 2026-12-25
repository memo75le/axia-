from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1062Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1062Result:
    if not key:
        raise ValueError("E_UNIT_1062_INVALID")
    if not value:
        raise ValueError("E_UNIT_1062_INVALID")
    return Unit1062Result(key=key, value=value)
