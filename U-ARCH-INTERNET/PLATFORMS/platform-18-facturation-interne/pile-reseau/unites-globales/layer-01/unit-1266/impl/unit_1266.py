from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1266Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1266Result:
    if not key:
        raise ValueError("E_UNIT_1266_INVALID")
    if not value:
        raise ValueError("E_UNIT_1266_INVALID")
    return Unit1266Result(key=key, value=value)
