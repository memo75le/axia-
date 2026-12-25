from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0875Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0875Result:
    if not key:
        raise ValueError("E_UNIT_0875_INVALID")
    if not value:
        raise ValueError("E_UNIT_0875_INVALID")
    return Unit0875Result(key=key, value=value)
