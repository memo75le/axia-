from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1332Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1332Result:
    if not key:
        raise ValueError("E_UNIT_1332_INVALID")
    if not value:
        raise ValueError("E_UNIT_1332_INVALID")
    return Unit1332Result(key=key, value=value)
