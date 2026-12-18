from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1262Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1262Result:
    if not key:
        raise ValueError("E_UNIT_1262_INVALID")
    if not value:
        raise ValueError("E_UNIT_1262_INVALID")
    return Unit1262Result(key=key, value=value)
