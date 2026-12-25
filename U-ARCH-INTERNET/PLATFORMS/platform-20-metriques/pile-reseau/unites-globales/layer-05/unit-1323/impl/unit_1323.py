from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1323Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1323Result:
    if not key:
        raise ValueError("E_UNIT_1323_INVALID")
    if not value:
        raise ValueError("E_UNIT_1323_INVALID")
    return Unit1323Result(key=key, value=value)
