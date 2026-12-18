from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1194Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1194Result:
    if not key:
        raise ValueError("E_UNIT_1194_INVALID")
    if not value:
        raise ValueError("E_UNIT_1194_INVALID")
    return Unit1194Result(key=key, value=value)
