from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0840Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0840Result:
    if not key:
        raise ValueError("E_UNIT_0840_INVALID")
    if not value:
        raise ValueError("E_UNIT_0840_INVALID")
    return Unit0840Result(key=key, value=value)
