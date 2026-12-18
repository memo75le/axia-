from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1346Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1346Result:
    if not key:
        raise ValueError("E_UNIT_1346_INVALID")
    if not value:
        raise ValueError("E_UNIT_1346_INVALID")
    return Unit1346Result(key=key, value=value)
