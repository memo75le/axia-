from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1307Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1307Result:
    if not key:
        raise ValueError("E_UNIT_1307_INVALID")
    if not value:
        raise ValueError("E_UNIT_1307_INVALID")
    return Unit1307Result(key=key, value=value)
