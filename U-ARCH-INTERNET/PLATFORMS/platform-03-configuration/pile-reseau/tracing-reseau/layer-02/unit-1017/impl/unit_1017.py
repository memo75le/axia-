from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1017Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1017Result:
    if not key:
        raise ValueError("E_UNIT_1017_INVALID")
    if not value:
        raise ValueError("E_UNIT_1017_INVALID")
    return Unit1017Result(key=key, value=value)
