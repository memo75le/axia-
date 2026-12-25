from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1226Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1226Result:
    if not key:
        raise ValueError("E_UNIT_1226_INVALID")
    if not value:
        raise ValueError("E_UNIT_1226_INVALID")
    return Unit1226Result(key=key, value=value)
