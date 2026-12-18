from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0649Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0649Result:
    if not key:
        raise ValueError("E_UNIT_0649_INVALID")
    if not value:
        raise ValueError("E_UNIT_0649_INVALID")
    return Unit0649Result(key=key, value=value)
