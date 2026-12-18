from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0798Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0798Result:
    if not key:
        raise ValueError("E_UNIT_0798_INVALID")
    if not value:
        raise ValueError("E_UNIT_0798_INVALID")
    return Unit0798Result(key=key, value=value)
