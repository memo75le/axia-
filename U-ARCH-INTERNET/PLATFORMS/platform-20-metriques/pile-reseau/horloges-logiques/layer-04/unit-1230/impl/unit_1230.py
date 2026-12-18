from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1230Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1230Result:
    if not key:
        raise ValueError("E_UNIT_1230_INVALID")
    if not value:
        raise ValueError("E_UNIT_1230_INVALID")
    return Unit1230Result(key=key, value=value)
