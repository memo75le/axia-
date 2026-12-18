from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1126Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1126Result:
    if not key:
        raise ValueError("E_UNIT_1126_INVALID")
    if not value:
        raise ValueError("E_UNIT_1126_INVALID")
    return Unit1126Result(key=key, value=value)
