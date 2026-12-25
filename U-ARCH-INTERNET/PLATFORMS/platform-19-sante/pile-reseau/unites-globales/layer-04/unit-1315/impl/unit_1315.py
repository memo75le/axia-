from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1315Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1315Result:
    if not key:
        raise ValueError("E_UNIT_1315_INVALID")
    if not value:
        raise ValueError("E_UNIT_1315_INVALID")
    return Unit1315Result(key=key, value=value)
