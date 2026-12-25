from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0473Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0473Result:
    if not key:
        raise ValueError("E_UNIT_0473_INVALID")
    if not value:
        raise ValueError("E_UNIT_0473_INVALID")
    return Unit0473Result(key=key, value=value)
