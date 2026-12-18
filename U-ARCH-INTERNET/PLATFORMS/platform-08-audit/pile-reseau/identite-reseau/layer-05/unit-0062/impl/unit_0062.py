from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0062Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0062Result:
    if not key:
        raise ValueError("E_UNIT_0062_INVALID")
    if not value:
        raise ValueError("E_UNIT_0062_INVALID")
    return Unit0062Result(key=key, value=value)
