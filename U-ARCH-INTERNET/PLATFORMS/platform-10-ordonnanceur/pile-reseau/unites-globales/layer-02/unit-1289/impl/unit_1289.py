from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1289Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1289Result:
    if not key:
        raise ValueError("E_UNIT_1289_INVALID")
    if not value:
        raise ValueError("E_UNIT_1289_INVALID")
    return Unit1289Result(key=key, value=value)
