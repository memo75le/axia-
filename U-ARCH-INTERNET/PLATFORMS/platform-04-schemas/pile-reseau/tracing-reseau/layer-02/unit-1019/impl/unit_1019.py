from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1019Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1019Result:
    if not key:
        raise ValueError("E_UNIT_1019_INVALID")
    if not value:
        raise ValueError("E_UNIT_1019_INVALID")
    return Unit1019Result(key=key, value=value)
