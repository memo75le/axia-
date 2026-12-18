from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0787Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0787Result:
    if not key:
        raise ValueError("E_UNIT_0787_INVALID")
    if not value:
        raise ValueError("E_UNIT_0787_INVALID")
    return Unit0787Result(key=key, value=value)
