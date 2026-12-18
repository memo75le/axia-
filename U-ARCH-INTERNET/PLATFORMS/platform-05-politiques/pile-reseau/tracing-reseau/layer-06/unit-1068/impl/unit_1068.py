from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1068Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1068Result:
    if not key:
        raise ValueError("E_UNIT_1068_INVALID")
    if not value:
        raise ValueError("E_UNIT_1068_INVALID")
    return Unit1068Result(key=key, value=value)
