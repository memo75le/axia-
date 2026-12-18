from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0054Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0054Result:
    if not key:
        raise ValueError("E_UNIT_0054_INVALID")
    if not value:
        raise ValueError("E_UNIT_0054_INVALID")
    return Unit0054Result(key=key, value=value)
