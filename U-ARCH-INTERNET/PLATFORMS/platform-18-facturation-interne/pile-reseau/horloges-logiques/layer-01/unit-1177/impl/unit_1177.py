from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1177Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1177Result:
    if not key:
        raise ValueError("E_UNIT_1177_INVALID")
    if not value:
        raise ValueError("E_UNIT_1177_INVALID")
    return Unit1177Result(key=key, value=value)
