from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0295Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0295Result:
    if not key:
        raise ValueError("E_UNIT_0295_INVALID")
    if not value:
        raise ValueError("E_UNIT_0295_INVALID")
    return Unit0295Result(key=key, value=value)
