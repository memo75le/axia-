from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1244Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1244Result:
    if not key:
        raise ValueError("E_UNIT_1244_INVALID")
    if not value:
        raise ValueError("E_UNIT_1244_INVALID")
    return Unit1244Result(key=key, value=value)
