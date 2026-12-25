from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1291Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1291Result:
    if not key:
        raise ValueError("E_UNIT_1291_INVALID")
    if not value:
        raise ValueError("E_UNIT_1291_INVALID")
    return Unit1291Result(key=key, value=value)
