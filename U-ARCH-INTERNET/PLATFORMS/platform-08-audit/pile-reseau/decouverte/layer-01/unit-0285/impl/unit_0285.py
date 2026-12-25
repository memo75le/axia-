from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0285Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0285Result:
    if not key:
        raise ValueError("E_UNIT_0285_INVALID")
    if not value:
        raise ValueError("E_UNIT_0285_INVALID")
    return Unit0285Result(key=key, value=value)
