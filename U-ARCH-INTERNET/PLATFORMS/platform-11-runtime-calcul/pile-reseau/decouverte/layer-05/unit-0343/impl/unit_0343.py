from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0343Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0343Result:
    if not key:
        raise ValueError("E_UNIT_0343_INVALID")
    if not value:
        raise ValueError("E_UNIT_0343_INVALID")
    return Unit0343Result(key=key, value=value)
