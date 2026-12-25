from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1127Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1127Result:
    if not key:
        raise ValueError("E_UNIT_1127_INVALID")
    if not value:
        raise ValueError("E_UNIT_1127_INVALID")
    return Unit1127Result(key=key, value=value)
