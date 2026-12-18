from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0412Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0412Result:
    if not key:
        raise ValueError("E_UNIT_0412_INVALID")
    if not value:
        raise ValueError("E_UNIT_0412_INVALID")
    return Unit0412Result(key=key, value=value)
