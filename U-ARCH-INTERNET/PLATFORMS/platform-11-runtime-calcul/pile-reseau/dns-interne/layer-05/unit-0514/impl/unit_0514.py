from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0514Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0514Result:
    if not key:
        raise ValueError("E_UNIT_0514_INVALID")
    if not value:
        raise ValueError("E_UNIT_0514_INVALID")
    return Unit0514Result(key=key, value=value)
