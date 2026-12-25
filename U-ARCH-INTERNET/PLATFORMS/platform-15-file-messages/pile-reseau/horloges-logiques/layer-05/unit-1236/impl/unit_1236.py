from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1236Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1236Result:
    if not key:
        raise ValueError("E_UNIT_1236_INVALID")
    if not value:
        raise ValueError("E_UNIT_1236_INVALID")
    return Unit1236Result(key=key, value=value)
