from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1151Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1151Result:
    if not key:
        raise ValueError("E_UNIT_1151_INVALID")
    if not value:
        raise ValueError("E_UNIT_1151_INVALID")
    return Unit1151Result(key=key, value=value)
