from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0004Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0004Result:
    if not key:
        raise ValueError("E_UNIT_0004_INVALID")
    if not value:
        raise ValueError("E_UNIT_0004_INVALID")
    return Unit0004Result(key=key, value=value)
