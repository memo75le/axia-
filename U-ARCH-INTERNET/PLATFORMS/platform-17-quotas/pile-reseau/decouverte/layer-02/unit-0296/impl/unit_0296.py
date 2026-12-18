from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0296Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0296Result:
    if not key:
        raise ValueError("E_UNIT_0296_INVALID")
    if not value:
        raise ValueError("E_UNIT_0296_INVALID")
    return Unit0296Result(key=key, value=value)
