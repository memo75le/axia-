from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0992Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0992Result:
    if not key:
        raise ValueError("E_UNIT_0992_INVALID")
    if not value:
        raise ValueError("E_UNIT_0992_INVALID")
    return Unit0992Result(key=key, value=value)
