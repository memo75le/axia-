from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0362Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0362Result:
    if not key:
        raise ValueError("E_UNIT_0362_INVALID")
    if not value:
        raise ValueError("E_UNIT_0362_INVALID")
    return Unit0362Result(key=key, value=value)
