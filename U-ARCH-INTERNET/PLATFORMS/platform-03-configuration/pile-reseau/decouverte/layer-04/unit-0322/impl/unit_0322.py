from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0322Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0322Result:
    if not key:
        raise ValueError("E_UNIT_0322_INVALID")
    if not value:
        raise ValueError("E_UNIT_0322_INVALID")
    return Unit0322Result(key=key, value=value)
