from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0199Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0199Result:
    if not key:
        raise ValueError("E_UNIT_0199_INVALID")
    if not value:
        raise ValueError("E_UNIT_0199_INVALID")
    return Unit0199Result(key=key, value=value)
