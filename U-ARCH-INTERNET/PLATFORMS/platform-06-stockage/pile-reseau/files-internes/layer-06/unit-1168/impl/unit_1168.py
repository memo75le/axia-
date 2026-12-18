from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1168Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1168Result:
    if not key:
        raise ValueError("E_UNIT_1168_INVALID")
    if not value:
        raise ValueError("E_UNIT_1168_INVALID")
    return Unit1168Result(key=key, value=value)
