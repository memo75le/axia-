from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0184Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0184Result:
    if not key:
        raise ValueError("E_UNIT_0184_INVALID")
    if not value:
        raise ValueError("E_UNIT_0184_INVALID")
    return Unit0184Result(key=key, value=value)
