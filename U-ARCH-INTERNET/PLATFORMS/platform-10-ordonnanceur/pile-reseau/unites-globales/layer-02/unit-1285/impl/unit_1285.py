from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1285Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1285Result:
    if not key:
        raise ValueError("E_UNIT_1285_INVALID")
    if not value:
        raise ValueError("E_UNIT_1285_INVALID")
    return Unit1285Result(key=key, value=value)
