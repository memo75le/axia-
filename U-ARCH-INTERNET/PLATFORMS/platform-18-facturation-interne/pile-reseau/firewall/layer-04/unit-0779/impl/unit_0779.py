from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0779Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0779Result:
    if not key:
        raise ValueError("E_UNIT_0779_INVALID")
    if not value:
        raise ValueError("E_UNIT_0779_INVALID")
    return Unit0779Result(key=key, value=value)
