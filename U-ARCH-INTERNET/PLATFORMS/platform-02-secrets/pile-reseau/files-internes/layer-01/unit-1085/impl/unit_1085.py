from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1085Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1085Result:
    if not key:
        raise ValueError("E_UNIT_1085_INVALID")
    if not value:
        raise ValueError("E_UNIT_1085_INVALID")
    return Unit1085Result(key=key, value=value)
